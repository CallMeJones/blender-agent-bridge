"""Horrd provider contracts and failure paths. No live network."""
import hashlib
import io
import json
import os
import struct
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "addon"))

from claude_blender import asset_provider_execution, external_assets as assets


def glb(doc):
    payload = json.dumps(doc).encode()
    payload += b" " * (-len(payload) % 4)
    return struct.pack("<4sIII4s", b"glTF", 2, 20 + len(payload), len(payload), b"JSON") + payload


DATA = glb({"asset": {"version": "2.0"}})
URL = "https://horrd.com/assets/files/plant-model.glb"
MODEL = {"provider": "horrd", "kind": "Model", "license": "CC0-1.0", "id": "plant", "title": "Plant",
         "files": {"GLB": {"url": URL, "bytes": len(DATA), "sha256": hashlib.sha256(DATA).hexdigest()}}}


class HorrdTests(unittest.TestCase):
    def test_metadata_only(self):
        item = dict(MODEL, files=["GLB"], preview="https://example.org/preview")
        items = [item, dict(item, provider="other"), dict(item, id="../bad"), dict(item, license="CC BY")]
        with mock.patch.object(assets, "_urlopen_external", return_value=io.BytesIO(json.dumps({"items": items}).encode())) as fetch:
            result = assets.search_horrd_models(query="pot & plant", limit=300)
        self.assertEqual(result["count"], 1)
        self.assertEqual(result["models"][0]["thumbnail_url"], "")
        fetch.assert_called_once()
        request = fetch.call_args.args[0]
        self.assertIn("q=pot+%26+plant", request.full_url)
        self.assertIn("limit=50", request.full_url)
        self.assertFalse(request.has_header("Authorization"))

    def test_offline_and_invalid_inputs_do_not_connect(self):
        with mock.patch.object(assets, "_urlopen_external") as fetch:
            for query in ("", " " * 3, "a" * 201):
                self.assertFalse(assets.search_horrd_models(query=query)["ok"])
            for asset_id in ("../chair", "", "file:x", "test?a=b"):
                self.assertFalse(assets.download_horrd_model(asset_id=asset_id)["ok"])
            with assets.network_access_scope((False, True)):
                self.assertFalse(assets.search_horrd_models(query="chair")["ok"])
                self.assertFalse(assets.download_horrd_model(asset_id="chair")["ok"])
            fetch.assert_not_called()

    def test_metadata_refusals(self):
        for data in (b"invalid", b"[]", b"{}", b" " * (2 * 1024 * 1024 + 1)):
            with mock.patch.object(assets, "_urlopen_external", return_value=io.BytesIO(data)):
                self.assertFalse(assets.search_horrd_models(query="chair")["ok"])
        with mock.patch.object(assets, "_urlopen_external", side_effect=OSError("private-search")):
            self.assertNotIn("private-search", str(assets.search_horrd_models(query="private-search")))

    def test_refuse_redirect(self):
        with self.assertRaisesRegex(ValueError, "redirect"):
            assets._ExternalAssetRedirectHandler().redirect_request(
                assets.urllib.request.Request(URL), None, 302, "", {}, "https://example.org/test")

    def test_refuse_untrusted_file(self):
        with mock.patch.object(assets, "_download_file") as download:
            for overrides in ({"url": "https://example.org/test"}, {"bytes": 2**31}, {"sha256": ""}):
                record = dict(MODEL, files={"GLB": dict(MODEL["files"]["GLB"], **overrides)})
                with mock.patch.object(assets, "_horrd_metadata", return_value=(record, None)):
                    self.assertFalse(assets.download_horrd_model(asset_id="plant")["ok"])
            download.assert_not_called()

    def test_refuse_glb_with_external_resources(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory, "plant.glb")
            for group in ("buffers", "images"):
                data = glb({group: [{"uri": "sidecar"}]})
                path.write_bytes(data)
                self.assertFalse(assets._valid_horrd_glb(path, len(data), hashlib.sha256(data).hexdigest()))

    @mock.patch.object(assets, "_horrd_metadata", return_value=(MODEL, None))
    def test_worker_verifies_cache_and_refuses_changed_file(self, metadata):
        with tempfile.TemporaryDirectory() as cache:
            directory = Path(cache, "horrd", "plant")
            directory.mkdir(parents=True)
            path = directory / (hashlib.sha256(DATA).hexdigest() + ".glb")
            path.write_bytes(DATA)
            result = asset_provider_execution.execute(
                {"provider": "horrd"}, {"asset_id": "plant", "cache_dir": cache}, credentials={})
            self.assertTrue(result["ok"])
            self.assertEqual(result["source_url"], "https://horrd.com/asset/plant")
            path.write_bytes(b"x" * len(DATA))
            with mock.patch.object(assets, "_apply_model_import") as apply:
                self.assertFalse(assets.import_cached_asset(None, manifest=result)["ok"])
                apply.assert_not_called()
            self.assertFalse(assets.download_horrd_model(asset_id="plant", cache_dir=cache)["ok"])
            self.assertFalse(path.exists())
