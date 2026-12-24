"""Shared routing metadata for authored scripts and bounded helper operations."""

from __future__ import annotations

import re


SCRIPT_REQUEST_KEYWORDS = {
    "script",
    "python",
    "draft_script",
    "draft script",
    "trusted script",
}

EXPLICIT_SCRIPT_FALLBACK_KEYWORDS = {
    "custom code",
    "custom python",
    "custom blender python",
    "custom script",
    "custom node",
    "custom nodes",
    "custom node network",
    "custom material",
    "custom shader",
    "custom rig",
    "custom geometry node",
    "custom geometry nodes",
    "custom procedural",
    "procedural script",
    "procedural material",
    "procedural shader",
    "procedural geometry",
    "helper gap",
    "helper tools cannot express",
    "helpers cannot express",
    "no helper can express",
    "no helper tool can express",
    "requires custom python",
    "requires custom blender python",
}

SCRIPT_FALLBACK_KEYWORDS = SCRIPT_REQUEST_KEYWORDS | EXPLICIT_SCRIPT_FALLBACK_KEYWORDS

SEMANTIC_SCULPT_HELPER_TERMS = {
    "crease brush",
    "contour sculpt",
    "form aware brush",
    "form-aware brush",
    "pinch brush",
    "screen space sculpt",
    "screen-space sculpt",
    "semantic mesh region",
    "semantic region",
    "semantic sculpt",
    "tangent relax",
}

EXPLICIT_HELPER_PREFERENCE_TERMS = {
    "bounded helper",
    "bounded helpers",
    "do not use python",
    "don't use python",
    "helper based",
    "helper-based",
    "helper backed",
    "helper-backed",
    "helper only",
    "helpers only",
    "helper path",
    "no python",
    "no script",
    "no scripts",
    "prefer helper",
    "prefer helpers",
    "structured helper",
    "structured helpers",
    "use helper",
    "use helpers",
    "using helper",
    "using helpers",
    "via helper",
    "via helpers",
    "with helper",
    "with helpers",
    "without python",
    "without script",
    "without scripts",
}

EXPLICIT_SCRIPT_PREFERENCE_TERMS = {
    "avoid helpers",
    "do not use helper",
    "do not use helpers",
    "don't use helper",
    "don't use helpers",
    "no helper",
    "no helpers",
    "not the helper path",
    "without helper",
    "without helpers",
}

AUTHORED_MUTATION_ACTION_TERMS = {
    "add",
    "animate",
    "apply",
    "block",
    "build",
    "bounce",
    "bridge",
    "convert",
    "create",
    "design",
    "edit",
    "extrude",
    "generate",
    "improve",
    "inset",
    "make",
    "merge",
    "mirror",
    "model",
    "modify",
    "polish",
    "rebuild",
    "recreate",
    "refine",
    "repair",
    "reveal",
    "rig",
    "sculpt",
    "shade",
    "texture",
    "turn",
    "solidify",
    "symmetrize",
    "wave",
    "write",
}

AUTHORED_MUTATION_ACTION_ALIASES = {
    "adding": "add",
    "animating": "animate",
    "applying": "apply",
    "blocking": "block",
    "building": "build",
    "converting": "convert",
    "creating": "create",
    "designing": "design",
    "editing": "edit",
    "generating": "generate",
    "improving": "improve",
    "making": "make",
    "modeling": "model",
    "modelling": "model",
    "modifying": "modify",
    "polishing": "polish",
    "rebuilding": "rebuild",
    "recreating": "recreate",
    "refining": "refine",
    "repairing": "repair",
    "rigging": "rig",
    "sculpting": "sculpt",
    "shading": "shade",
    "texturing": "texture",
    "writing": "write",
}

STRONG_AUTHORED_CREATION_ACTION_TERMS = {
    "build",
    "create",
    "design",
    "generate",
    "model",
    "rebuild",
    "recreate",
    "sculpt",
}

AUTHORED_MUTATION_DOMAIN_TERMS = {
    "albedo",
    "animation",
    "armature",
    "array",
    "boolean",
    "base color",
    "camera",
    "cat",
    "character",
    "coffee machine",
    "color",
    "colour",
    "curve",
    "driver",
    "emission",
    "bounce",
    "furniture",
    "geometry",
    "geometry node",
    "geometry nodes",
    "hard surface",
    "hard-surface",
    "keyframe",
    "jump",
    "light",
    "lookdev",
    "look-dev",
    "material",
    "mesh",
    "metallic",
    "model",
    "modifier",
    "node graph",
    "node network",
    "normal map",
    "object",
    "particle",
    "pbr",
    "motion",
    "primitive",
    "product",
    "procedural",
    "prop",
    "rig",
    "roughness",
    "scene",
    "shader",
    "shape key",
    "storyboard",
    "turntable",
    "texture",
    "vehicle",
    "wave",
}

AUTHORED_MUTATION_SUBJECT_TERMS = {
    "animal",
    "avatar",
    "body",
    "car",
    "chair",
    "creature",
    "cube",
    "environment",
    "figure",
    "human",
    "lamp",
    "person",
    "robot",
    "set",
    "sphere",
    "table",
    "wall panel",
}

PROJECT_FILE_CREATE_TERMS = {
    "create a new blender project",
    "create a new project",
    "create project",
    "new blender file",
    "new blender project",
    "new project",
}

PROJECT_FILE_OPEN_TERMS = {
    "open a blend",
    "open blend",
    "open blender file",
    "open current blend",
    "open file",
    "open my blend",
    "open the blend",
    "open this blend",
}

PROJECT_FILE_SAVE_TERMS = {
    "autosave",
    "save current blend",
    "save my blend",
    "save blend",
    "save copy",
    "save project",
    "save the blend",
    "save the project",
    "save this blend",
}

RENDER_JOB_OPERATION_TERMS = {
    "final render",
    "render animation",
    "render an animation",
    "render final animation",
    "render frames",
    "render job",
    "render the animation",
    "render the final animation",
    "start render",
}

RENDER_SETUP_OPERATION_TERMS = {
    "configure render",
    "render settings",
    "render setup",
    "set up render",
    "setup render",
}

LOOKDEV_REVIEW_OPERATION_TERMS = {
    "create a lookdev turntable review",
    "create lookdev turntable review",
    "look-dev turntable review",
    "look dev turntable review",
    "lookdev review",
    "lookdev turntable",
    "studio presentation",
    "turntable review",
}

INSPECTION_RENDER_TERMS = {
    "close-up render",
    "close-up renders",
    "inspection render",
    "inspection renders",
    "underside render",
    "underside renders",
}

OPERATIONAL_HELPER_REQUEST_TERMS = {
    *PROJECT_FILE_CREATE_TERMS,
    *PROJECT_FILE_OPEN_TERMS,
    *PROJECT_FILE_SAVE_TERMS,
    *RENDER_JOB_OPERATION_TERMS,
    *RENDER_SETUP_OPERATION_TERMS,
    *LOOKDEV_REVIEW_OPERATION_TERMS,
    "assemble video",
    "asset import",
    "bake map",
    "bake maps",
    "bake ao",
    "bake diffuse",
    "bake normal",
    "bpy.ops.object.bake",
    "capture a playblast",
    "capture evidence",
    "capture inspection render",
    "capture inspection renders",
    "capture playblast",
    "capture screenshot",
    "capture screenshots",
    "capture viewport",
    "download",
    "download asset",
    "download model",
    "environment map",
    "export",
    "export file",
    "external asset",
    "frame sequence",
    "hdri",
    "import",
    "import asset",
    "import an asset",
    "import model",
    "persistent bake",
    "poly haven",
    "polyhaven",
    "make a studio presentation",
    "mesh quality",
    "modeling quality",
    "render pass",
    "render passes",
    "shader aov",
    "studio shot",
    "horrd",
    "sketchfab",
    "validate render",
    "validate model",
    "aov",
    "cryptomatte",
}

_AUTHORED_RESIDUAL_STOP_WORDS = {
    "a",
    "an",
    "and",
    "as",
    "at",
    "before",
    "for",
    "from",
    "in",
    "into",
    "it",
    "me",
    "my",
    "of",
    "on",
    "or",
    "please",
    "the",
    "then",
    "this",
    "to",
    "with",
}

ANIMATION_AUTHORING_EXPLICIT_TERMS = {
    "animate",
    "animating",
    "animation blocking",
    "block key pose",
    "block key poses",
    "create keyframe",
    "create keyframes",
    "follow path",
    "keyframe",
    "keyframing",
    "keyframes",
    "motion arc",
    "pose hold",
    "retime",
    "retiming",
    "rig pose",
}

ANIMATION_AUTHORING_MOTION_TERMS = {
    "anticipation",
    "bounce",
    "camera dolly",
    "camera move",
    "camera orbit",
    "dolly",
    "jump",
    "orbit",
    "pulse",
    "reveal",
    "settle",
    "squash",
    "stagger",
    "stretch",
    "turntable",
    "wave",
}

ANIMATION_AUTHORING_CONTEXT_TERMS = {
    "action",
    "animation",
    "f-curve",
    "fcurve",
    "frame",
    "frames",
    "keyframe",
    "keyframes",
    "motion",
    "pose",
    "shot",
    "timeline",
    "timing",
}

ANIMATION_AUTHORING_SUBJECT_TERMS = {
    "arm",
    "ball",
    "camera",
    "character",
    "cube",
    "figure",
    "hand",
    "head",
    "it",
    "light",
    "logo",
    "mesh",
    "object",
    "product",
    "prop",
    "rig",
    "robot",
    "sphere",
    "target",
    "text",
    "them",
    "vehicle",
}

ANIMATION_REVIEW_TERMS = {
    "animation brief",
    "animation helper",
    "animation helpers",
    "animation workflow",
    "contact sliding",
    "f-curve",
    "fcurve",
    "inspection render",
    "inspection renders",
    "key pose",
    "key poses",
    "motion arc",
    "playblast",
    "pose clarity",
    "spacing",
    "timing",
}

MATERIAL_AUTHORING_TERMS = {
    "material",
    "node graph",
    "node network",
    "procedural texture",
    "shader",
    "texture",
}

_AMBIGUOUS_ACTION_NOUN_TERMS = {
    "bounce",
    "bridge",
    "model",
    "reveal",
    "rig",
    "texture",
    "wave",
}

INSPECTION_LEADING_TERMS = {
    "analyze",
    "analyse",
    "check",
    "compare",
    "diagnose",
    "inspect",
    "list",
    "review",
    "show",
    "summarize",
    "validate",
}

SCRIPT_FIRST_ADVISORY_CODES = {
    "advanced_workflow_helper_required",
    "camera_animation_helper_required",
    "creation_helper_required",
    "material_helper_required",
    "procedural_3d_helper_required",
    "two_d_storyboard_helper_required",
}

REFERENCE_MODEL_ACTION_TERMS = {
    "analyze",
    "analyse",
    "build",
    "carve",
    "compare",
    "construct",
    "create",
    "evaluate",
    "improve",
    "make",
    "match",
    "model",
    "modeling",
    "modelled",
    "modeled",
    "rebuild",
    "recreate",
    "refine",
    "remesh",
    "remeshing",
    "remodel",
    "repair",
    "review",
    "sculpt",
}

REFERENCE_MODEL_SOURCE_TERMS = {
    "attached image",
    "attached photo",
    "attached picture",
    "attached reference",
    "based on reference",
    "based on the image",
    "based on the photo",
    "compare to reference",
    "example image",
    "example photo",
    "example picture",
    "from image",
    "from photo",
    "from picture",
    "from reference",
    "like the reference",
    "match reference",
    "match the reference",
    "reference image",
    "reference photo",
    "reference picture",
    "reference guide",
    "reference guides",
    "reference parts",
    "part graph",
    "part-aware",
    "part aware",
    "organic base mesh",
    "base mesh from reference",
    "feature stack",
    "feature stacks",
    "eye stack",
    "muzzle stack",
    "ear stack",
    "reference views",
    "reference image intake",
    "image intake",
    "foreground mask",
    "mask image",
    "segmentation mask",
    "alpha mask",
    "silhouette mask",
    "multi-view reference",
    "multiview reference",
    "visual hull",
    "implicit shape",
    "implicit model",
    "shape program",
    "shape graph",
    "signed distance field",
    "sdf model",
    "adaptive dual contour",
    "octree refinement",
    "localized refinement",
    "depth fusion",
    "depth map",
    "depth maps",
    "depth surface",
    "sparse depth",
    "reference fitting",
    "reference fitter",
    "multi-view fit",
    "multiview fit",
    "front and side reference",
    "front side reference",
    "orthographic reference views",
    "using the reference",
    "using this image",
    "visual reference",
}

REFERENCE_MODEL_QUALITY_TERMS = {
    "anatomy",
    "anatomy parts",
    "named parts",
    "part graph",
    "part-aware",
    "part aware",
    "organic base mesh",
    "base mesh from reference",
    "feature stack",
    "feature stacks",
    "eye stack",
    "muzzle stack",
    "ear stack",
    "feature placement",
    "form continuity",
    "landmark placement",
    "landmark reconstruction",
    "3d landmark",
    "3d landmarks",
    "model quality",
    "modeling quality",
    "benchmark profile",
    "metric profile",
    "proportion",
    "proportions",
    "primary mass",
    "primary masses",
    "quality pass",
    "quality gate",
    "quality rubric",
    "reference benchmark",
    "reference match",
    "reference score",
    "reference scoring",
    "multi-view score",
    "multiview score",
    "redline repair",
    "auto reference repair",
    "automatic reference repair",
    "silhouette",
    "surface quality",
    "adaptive remesh",
    "adaptive remeshing",
    "form aware sculpt",
    "form-aware sculpt",
    "visual hull",
    "implicit shape",
    "implicit model",
    "shape program",
    "shape graph",
    "signed distance field",
    "sdf model",
    "smooth boolean form",
    "adaptive dual contour",
    "octree refinement",
    "localized refinement",
    "depth fusion",
    "depth surface",
    "reference fitting",
    "multi-view fit",
    "multiview fit",
    "visual match",
}

ANIMATION_HELPER_GAP_TERMS = {
    "helper gap",
    "helpers cannot express",
    "helper tools cannot express",
    "workflow cannot express",
    "no helper can express",
    "no helper tool can express",
    "script_fallback_policy",
    "script fallback policy",
    "fallback allowed",
    "requires custom blender python",
    "requires custom python",
}

HELPER_GAP_TERMS = ANIMATION_HELPER_GAP_TERMS | {
    "custom code",
    "custom script",
    "custom node",
    "custom nodes",
    "custom node network",
    "custom material",
    "custom shader",
    "custom rig",
    "custom geometry node",
    "custom geometry nodes",
    "custom procedural",
    "procedural script",
    "procedural material",
    "procedural shader",
    "procedural geometry",
    "no direct helper",
    "helper fallback approved",
}

HELPER_FIRST_SCRIPT_GROUPS = {
    "project_files",
    "selection",
    "basic_edit",
    "materials",
    "animation",
    "camera_render",
    "external_assets",
    "advanced_create",
    "refinement",
    "vehicle",
    "product",
    "character",
    "rigging",
    "curves_text",
    "particles",
    "geometry_nodes",
    "advanced_workflow",
    "two_d_storyboard",
    "procedural_3d",
    "simulation_setup",
    "preview_control",
}

STRICT_HELPER_FIRST_SCRIPT_GROUPS = {
    "external_assets",
    "project_files",
    "render_outputs",
}
PRIVILEGED_SCRIPT_FALLBACK_GROUPS = {
    "external_assets",
    "project_files",
}
BOUNDED_HELPER_SCRIPT_ESCALATION_TERMS = {
    "custom node",
    "custom nodes",
    "custom node network",
    "custom shader node",
    "custom shader nodes",
    "custom shader graph",
    "custom material",
    "custom compositor",
    "compositor graph",
    "procedural geometry",
}
BOUNDED_HELPER_SCRIPT_ESCALATION_GROUPS = {"render_outputs", "procedural_textures"}

STRICT_HELPER_FIRST_SCRIPT_CODES = {
    "external_asset_workflow_required",
    "project_file_helper_required",
    "simulation_helper_required",
}

HELPER_FIRST_SCRIPT_RULES = (
    {
        "code": "advanced_workflow_helper_required",
        "terms": {
            "advanced workflow",
            "advanced 3d",
            "advanced 2d",
            "advanced animation",
            "which tools",
            "what tools",
            "helper path",
            "workflow plan",
            "director workflow",
        },
        "message": (
            "Use the advanced workflow planner and domain helpers before drafting Python for broad advanced "
            "3D, 2D, animation, simulation, or compositor/render work."
        ),
        "recommended_tools": [
            "plan_director_workflow",
            "plan_advanced_scene_workflow",
            "get_2d_animation_details",
            "get_geometry_nodes_details",
            "get_simulation_details",
            "get_render_camera_compositor_details",
        ],
    },
    {
        "code": "two_d_storyboard_helper_required",
        "terms": {
            "storyboard",
            "animatic",
            "2d animation",
            "2d scene",
            "cutout",
            "cut-out",
            "motion graphic",
            "motion graphics",
            "grease pencil",
            "grease-pencil",
        },
        "message": (
            "Inspect 2D/storyboard state, then compose text, curve, camera, and evidence helpers before "
            "using trusted Python for custom Grease Pencil or vector work."
        ),
        "recommended_tools": [
            "get_2d_animation_details",
            "create_text_object",
            "create_curve_path",
            "create_camera_dolly_animation",
            "capture_animation_playblast",
        ],
    },
    {
        "code": "procedural_3d_helper_required",
        "terms": {
            "array stack",
            "modifier stack",
            "procedural array",
            "object kit",
            "kitbash",
            "scatter grid",
            "radial array",
            "modular wall panel",
            "wall panel",
            "mechanical part",
            "pipe run",
            "hard surface",
            "hard-surface",
            "implicit shape",
            "implicit model",
            "shape program",
            "shape graph",
            "signed distance field",
            "sdf model",
            "sdf sculpt",
            "adaptive dual contour",
            "octree refinement",
            "localized refinement",
            "non destructive",
            "non-destructive",
            "edit mesh",
            "extrude",
            "inset",
            "loop cut",
            "loop-cut",
            "knife",
            "proportional edit",
            "bridge loops",
            "bridge edge loops",
            "dissolve",
            "merge by distance",
            "curve to mesh",
            "convert curve",
            "boolean",
            "boolean cutter",
            "boolean difference",
            "cutter",
            "mirror",
            "mirror model",
            "symmetry",
            "symmetrize",
            "solidify",
            "screw",
            "thread",
            "spiral",
            "mesh quality",
            "modeling quality",
            "validate model",
            "non-manifold",
            "loose geometry",
            "missing materials",
            "wall thickness",
        },
        "message": (
            "Use procedural modeling helpers and geometry-node inspection before drafting Python for common "
            "bounded mesh edits, mesh-quality diagnostics, curve conversion, non-destructive array/bevel/weighted-normal, boolean, mirror, symmetry, solidify, or screw stacks."
        ),
        "recommended_tools": [
            "plan_advanced_scene_workflow",
            "get_geometry_nodes_details",
            "inspect_modeling_quality",
            "prepare_reference_images",
            "create_reference_guides_from_annotations",
            "create_multiview_reference_guides",
            "create_multiview_visual_hull",
            "create_multiview_depth_surface",
            "fit_surface_to_multiview_references",
            "create_reference_modeling_guides",
            "inspect_reference_modeling_guides",
            "compare_model_to_reference",
            "evaluate_multiview_reference_match",
            "auto_reference_sculpt_repair",
            "evaluate_reference_model_benchmark",
            "create_reference_blockout",
            "compile_shape_program",
            "inspect_shape_program",
            "update_shape_program",
            "sample_shape_program_sdf",
            "create_reference_part_graph",
            "build_part_aware_base_mesh",
            "create_eye_stack",
            "create_muzzle_stack",
            "create_ear_stack",
            "create_part_weight_vertex_groups",
            "create_fur_flow_field_from_parts",
            "create_directional_fur_curves",
            "apply_procedural_array_stack",
            "edit_mesh",
            "curve_to_mesh",
            "boolean_op",
            "mirror_model",
            "symmetrize_model",
            "solidify_model",
            "screw_model",
            "add_geometry_nodes_modifier",
            "add_bevel_and_subsurf",
        ],
    },
    {
        "code": "camera_animation_helper_required",
        "terms": {
            "camera dolly",
            "dolly shot",
            "camera move",
            "camera animation",
            "lens keyframe",
            "animate camera",
            "directed shot",
            "shot template",
        },
        "message": "Use camera orbit or dolly helpers when the requested move has explicit targets and coordinates; otherwise inspect before trusted custom animation Python.",
        "recommended_tools": [
            "create_camera_orbit",
            "create_camera_dolly_animation",
            "set_camera_settings",
            "capture_animation_playblast",
        ],
    },
    {
        "code": "simulation_setup_helper_required",
        "terms": {
            "cloth simulation",
            "cloth sim",
            "add cloth",
            "physics setup",
            "simulation setup",
            "add particle system",
            "particle system",
        },
        "message": (
            "Use bounded simulation setup helpers before drafting Python for common cloth or particle "
            "simulation setup; inspect cache state before any persistent bake."
        ),
        "recommended_tools": [
            "get_simulation_details",
            "add_cloth_simulation_to_selected",
            "add_particle_system_to_selected",
            "inspect_simulation_bake",
        ],
    },
    {
        "code": "external_asset_workflow_required",
        "terms": {
            "poly haven",
            "polyhaven",
            "horrd",
            "sketchfab",
            "external asset",
            "asset download",
            "download asset",
            "download model",
            "import asset",
            "import model",
            "import hdri",
            "import texture",
            "environment map",
        },
        "message": (
            "Use the external asset discovery, async download/cache job, and queued import helpers before "
            "drafting Python for asset download or import."
        ),
        "recommended_tools": [
            "plan_asset_import_workflow",
            "search_poly_haven_assets",
            "search_horrd_models",
            "search_sketchfab_models",
            "start_external_asset_download",
            "get_external_asset_job_status",
            "start_external_asset_import_job",
            "get_external_asset_import_job_status",
            "prepare_imported_asset_presentation",
        ],
    },
    {
        "code": "project_file_helper_required",
        "terms": {
            "save blend",
            "save as",
            "save-as",
            "save copy",
            "open blend",
            "open file",
            "new project",
            "create project",
            "bpy.ops.wm.save_as_mainfile",
            "bpy.ops.wm.open_mainfile",
            "bpy.ops.wm.read_homefile",
        },
        "message": (
            "Use blend-file lifecycle helpers for save, open, and new-project work so user-confirmed paths, "
            "discard confirmation, and checkpoint policy stay enforced."
        ),
        "recommended_tools": [
            "get_blend_file_diagnostics",
            "save_blend_file",
            "open_blend_file",
            "create_new_blender_project",
            "autosave_current_blend_file",
        ],
    },
    {
        "code": "simulation_helper_required",
        "terms": {
            "persistent bake",
            "point cache",
            "bpy.ops.ptcache",
            "bpy.ops.fluid",
            "bake_all",
            "free_bake",
            "free_bake_all",
        },
        "message": (
            "Use simulation inspection and the fixed persistent-bake helper before drafting custom "
            "simulation bake Python."
        ),
        "recommended_tools": [
            "get_simulation_details",
            "inspect_simulation_bake",
            "add_cloth_simulation_to_selected",
            "stage_persistent_simulation_bake",
        ],
    },
    {
        "code": "creation_helper_required",
        "terms": {
            "add cube",
            "create cube",
            "add sphere",
            "create sphere",
            "add primitive",
            "create primitive",
            "add empty",
            "create empty",
            "add light",
            "create light",
            "add camera",
            "create camera",
            "add text",
            "create text",
            "create curve",
            "primitive_cube_add",
            "primitive_uv_sphere_add",
            "primitive_cone_add",
            "primitive_cylinder_add",
            "bpy.ops.object.empty_add",
            "bpy.ops.object.light_add",
            "bpy.ops.object.camera_add",
            "bpy.ops.object.text_add",
            "bpy.data.objects.new",
        },
        "message": (
            "Use creation helpers for bounded primitives, empties, lights, cameras, text, and curves before "
            "drafting Python."
        ),
        "recommended_tools": [
            "create_primitive",
            "create_empty",
            "add_light",
            "add_camera",
            "create_text_object",
            "create_curve_path",
            "prepare_reference_images",
            "create_reference_guides_from_annotations",
            "create_multiview_reference_guides",
            "create_reference_modeling_guides",
            "inspect_reference_modeling_guides",
            "create_reference_part_graph",
            "build_part_aware_base_mesh",
            "create_eye_stack",
            "create_muzzle_stack",
            "create_ear_stack",
            "create_part_weight_vertex_groups",
            "create_fur_flow_field_from_parts",
        ],
    },
    {
        "code": "material_helper_required",
        "terms": {
            "material",
            "shader",
            "make it red",
            "make it blue",
            "make it green",
            "base color",
            "emission",
            "roughness",
            "metallic",
            "image texture",
            "procedural texture",
            "procedural material",
            "procedural shader",
            "noise texture",
            "voronoi",
            "wave texture",
            "checker texture",
            "musgrave",
            "marble texture",
            "wood texture",
            "fabric texture",
            "texture map",
            "pbr",
            "normal map",
            "roughness map",
            "metallic map",
            "uv unwrap",
            "uv_unwrap",
            "uv map",
            "uv layout",
            "uv seams",
            "mark seams",
            "pack islands",
            "overlapping uvs",
            "texel density",
            "texture coordinates",
            "pbr",
            "arm map",
            "orm map",
            "ambient occlusion",
            "ao map",
            "bump map",
            "displacement map",
            "bake map",
            "bake maps",
            "baked map",
            "baked maps",
            "texture bake",
            "map bake",
            "bake ao",
            "bake normal",
            "bake diffuse",
            "bake base color",
            "bpy.ops.object.bake",
            "diffuse_color",
            "active_material",
            "bpy.data.materials",
            "principled bsdf",
        },
        "message": (
            "Use material and shader helpers before drafting Python for common color, emission, metallic, "
            "roughness, alpha, or material-assignment changes."
        ),
        "recommended_tools": [
            "assign_material_to_selected",
            "assign_emission_material_to_selected",
            "create_shader_material",
            "create_image_texture_material",
            "inspect_material_setup",
            "repair_material_setup",
            "bake_maps",
            "create_procedural_texture_material",
            "uv_unwrap",
            "mark_uv_seams",
            "inspect_uv_layout",
            "get_material_node_details",
            "get_shader_nodes_details",
        ],
    },
    {
        "code": "transform_helper_required",
        "terms": {
            "move selected",
            "move cube",
            "move object",
            "set location",
            "change location",
            "rotate selected",
            "scale selected",
            "set transform",
            ".location",
            ".rotation_euler",
            ".scale",
            "bpy.ops.transform",
        },
        "message": (
            "Use selection and transform helpers before drafting Python for common object location, rotation, "
            "or scale changes."
        ),
        "recommended_tools": [
            "list_scene_objects",
            "select_objects",
            "set_selected_location_delta",
            "set_selected_transform",
        ],
    },
    {
        "code": "scene_setting_helper_required",
        "terms": {
            "render settings",
            "render engine",
            "lookdev",
            "look-dev",
            "turntable review",
            "inspection still",
            "artifact validation",
            "render evidence",
            "denoise",
            "color management",
            "set resolution",
            "frame range",
            "render pass",
            "render passes",
            "aov",
            "aovs",
            "cryptomatte",
            "normal pass",
            "depth pass",
            "world background",
            "camera lens",
            "depth of field",
            "scene.render",
            "view_layer.use_pass",
            "view_layer.aovs",
            "scene.frame_start",
            "scene.frame_end",
            "scene.world",
            "camera.data.lens",
            "light.data.energy",
        },
        "message": (
            "Use render, camera, light, and world helpers before drafting Python for common scene setting changes."
        ),
        "recommended_tools": [
            "set_render_settings",
            "set_render_engine",
            "configure_render_outputs",
            "create_lookdev_turntable_review",
            "set_camera_settings",
            "set_world_background",
            "add_light",
            "add_camera",
            "apply_lighting_preset",
        ],
    },
)


def contains_keyword(text, keywords):
    normalized = str(text or "").lower()
    return any(str(keyword or "").lower() in normalized for keyword in keywords)


def contains_guard_term(text, term):
    normalized = str(text or "").lower()
    term_text = str(term or "").strip().lower()
    if not term_text:
        return False
    pattern = re.escape(term_text).replace(r"\ ", r"\s+")
    prefix = r"(?<![a-z0-9_])" if term_text[0].isalnum() else ""
    suffix = r"(?![a-z0-9_])" if term_text[-1].isalnum() else ""
    return bool(re.search(f"{prefix}{pattern}{suffix}", normalized))


def contains_any_guard_term(text, terms):
    return any(contains_guard_term(text, term) for term in terms)


def _without_guard_terms(text, terms):
    normalized = str(text or "").lower()
    for term in sorted(terms, key=lambda item: (-len(str(item)), str(item))):
        term_text = str(term or "").strip().lower()
        if not term_text:
            continue
        pattern = re.escape(term_text).replace(r"\ ", r"\s+")
        prefix = r"(?<![a-z0-9_])" if term_text[0].isalnum() else ""
        suffix = r"(?![a-z0-9_])" if term_text[-1].isalnum() else ""
        normalized = re.sub(f"{prefix}{pattern}{suffix}", " ", normalized)
    return re.sub(r"\s+", " ", normalized).strip()


def _has_meaningful_authored_residual(text):
    tokens = re.findall(r"[a-z0-9_]+", str(text or "").lower())
    ignored = _AUTHORED_RESIDUAL_STOP_WORDS | AUTHORED_MUTATION_ACTION_TERMS
    return any(token not in ignored for token in tokens)


def _matching_authored_actions(text):
    matches = {
        term
        for term in AUTHORED_MUTATION_ACTION_TERMS
        if contains_guard_term(text, term)
    }
    matches.update(
        canonical
        for alias, canonical in AUTHORED_MUTATION_ACTION_ALIASES.items()
        if contains_guard_term(text, alias)
    )
    return matches


def _request_clauses(text):
    return [
        clause.strip()
        for clause in re.split(
            r"(?:[,;.\n]+|\b(?:after that|and|then|afterwards|after|before)\b)",
            str(text or "").lower(),
        )
        if clause.strip()
    ]


def _is_script_first_authored_clause(clause):
    operational_clause = contains_any_guard_term(
        clause,
        OPERATIONAL_HELPER_REQUEST_TERMS,
    )
    authored_text = _without_guard_terms(
        clause,
        OPERATIONAL_HELPER_REQUEST_TERMS,
    )
    matching_actions = _matching_authored_actions(authored_text)
    if not matching_actions:
        return False
    if operational_clause and matching_actions.issubset(_AMBIGUOUS_ACTION_NOUN_TERMS):
        return False
    has_domain = contains_any_guard_term(
        authored_text,
        AUTHORED_MUTATION_DOMAIN_TERMS,
    )
    has_subject = contains_any_guard_term(
        authored_text,
        AUTHORED_MUTATION_SUBJECT_TERMS,
    )
    if has_domain or has_subject:
        return True
    return bool(
        contains_any_guard_term(
            authored_text,
            STRONG_AUTHORED_CREATION_ACTION_TERMS,
        )
        and _has_meaningful_authored_residual(authored_text)
    )


def is_reference_model_quality_request(text):
    """Return whether text explicitly asks to model or review against visual quality criteria."""

    has_action = contains_any_guard_term(text, REFERENCE_MODEL_ACTION_TERMS)
    has_source = contains_any_guard_term(text, REFERENCE_MODEL_SOURCE_TERMS)
    has_quality = contains_any_guard_term(text, REFERENCE_MODEL_QUALITY_TERMS)
    return has_action and (has_source or has_quality)


def has_explicit_animation_helper_gap(text):
    return contains_any_guard_term(text, ANIMATION_HELPER_GAP_TERMS)


def has_explicit_helper_gap(text):
    return contains_any_guard_term(text, HELPER_GAP_TERMS)


def prefers_bounded_helpers(text):
    if contains_any_guard_term(text, EXPLICIT_SCRIPT_PREFERENCE_TERMS):
        return False
    if contains_any_guard_term(text, EXPLICIT_HELPER_PREFERENCE_TERMS):
        return True
    if contains_any_guard_term(text, SCRIPT_REQUEST_KEYWORDS):
        return False
    return contains_any_guard_term(text, SEMANTIC_SCULPT_HELPER_TERMS)


def project_file_operation_kinds(text):
    kinds = set()
    if contains_any_guard_term(text, PROJECT_FILE_CREATE_TERMS):
        kinds.add("create")
    if contains_any_guard_term(text, PROJECT_FILE_OPEN_TERMS):
        kinds.add("open")
    if contains_any_guard_term(text, PROJECT_FILE_SAVE_TERMS):
        kinds.add("save")
    return kinds


def is_render_job_request(text):
    return contains_any_guard_term(text, RENDER_JOB_OPERATION_TERMS)


def is_render_setup_request(text):
    return contains_any_guard_term(text, RENDER_SETUP_OPERATION_TERMS)


def is_lookdev_review_request(text):
    return contains_any_guard_term(text, LOOKDEV_REVIEW_OPERATION_TERMS)


def is_inspection_render_request(text):
    return contains_any_guard_term(text, INSPECTION_RENDER_TERMS)


def is_script_first_authored_request(text):
    """Return whether any authored part should prefer one cohesive trusted script."""

    normalized = str(text or "").strip().lower()
    if not normalized or prefers_bounded_helpers(normalized):
        return False
    leading_term = normalized.split(maxsplit=1)[0].strip(".,:;!?")
    if leading_term in INSPECTION_LEADING_TERMS:
        return False
    return any(
        _is_script_first_authored_clause(clause)
        for clause in _request_clauses(normalized)
    )


def is_authored_animation_request(text):
    """Return whether the request contains animation generation or repair work."""

    normalized = str(text or "").strip().lower()
    if not normalized:
        return False
    leading_term = normalized.split(maxsplit=1)[0].strip(".,:;!?")
    if leading_term in INSPECTION_LEADING_TERMS:
        return False
    authored_text = _without_guard_terms(normalized, OPERATIONAL_HELPER_REQUEST_TERMS)
    if not authored_text:
        return False
    if contains_any_guard_term(authored_text, ANIMATION_AUTHORING_EXPLICIT_TERMS):
        return True
    has_motion = contains_any_guard_term(
        authored_text,
        ANIMATION_AUTHORING_MOTION_TERMS,
    )
    if not has_motion:
        return contains_any_guard_term(
            authored_text,
            AUTHORED_MUTATION_ACTION_TERMS,
        ) and contains_guard_term(authored_text, "animation")
    if (
        contains_any_guard_term(authored_text, MATERIAL_AUTHORING_TERMS)
        and not contains_guard_term(authored_text, "animation")
    ):
        return False
    has_action = bool(_matching_authored_actions(authored_text))
    if not has_action:
        return False
    if contains_any_guard_term(authored_text, ANIMATION_AUTHORING_CONTEXT_TERMS):
        return True
    return contains_any_guard_term(
        authored_text,
        ANIMATION_AUTHORING_SUBJECT_TERMS,
    )


def is_animation_workflow_request(text):
    """Return whether search should route to animation planning, execution, or review."""

    normalized = str(text or "").strip().lower()
    if not normalized:
        return False
    if is_authored_animation_request(normalized):
        return True
    if normalized in {"animation", "animation helper", "animation helpers", "animation workflow"}:
        return True
    if contains_guard_term(normalized, "animation") and not is_render_job_request(
        normalized
    ):
        return True
    leading_term = normalized.split(maxsplit=1)[0].strip(".,:;!?")
    if (
        leading_term in INSPECTION_LEADING_TERMS
        and contains_any_guard_term(normalized, {"render", "renders"})
        and contains_guard_term(normalized, "repair")
    ):
        return True
    return contains_any_guard_term(normalized, ANIMATION_REVIEW_TERMS)


def script_authoring_preflight():
    return {
        "version_check": "Read bpy.app.version before using version-sensitive Blender APIs.",
        "enum_check": (
            "Inspect the target RNA property's enum_items before assigning identifiers such as render engines, "
            "shading modes, interpolation, or node/socket types."
        ),
        "scene_check": "Resolve actual object, collection, material, action, rig, and node names before mutation.",
        "cohesion": "Use one coordinate/proportion system and one cohesive script per authored pass.",
        "idempotency": "Use stable names and replace or update prior pass outputs instead of silently duplicating them.",
        "failure_recovery": "Return exact traceback context; repair the script from the checkpoint before degrading scope.",
    }


def should_include_draft_script(text, matched_groups):
    if prefers_bounded_helpers(text):
        return False
    authored_request = is_script_first_authored_request(text)
    if not authored_request and not contains_keyword(text, SCRIPT_FALLBACK_KEYWORDS):
        return False
    matched = set(matched_groups or [])
    if matched.intersection(STRICT_HELPER_FIRST_SCRIPT_GROUPS):
        if authored_request:
            return True
        strict = matched.intersection(STRICT_HELPER_FIRST_SCRIPT_GROUPS)
        if strict.issubset(BOUNDED_HELPER_SCRIPT_ESCALATION_GROUPS) and contains_any_guard_term(text, BOUNDED_HELPER_SCRIPT_ESCALATION_TERMS):
            return True
        return False
    if contains_keyword(text, EXPLICIT_SCRIPT_FALLBACK_KEYWORDS):
        return True
    return True


def should_include_privileged_script(text, matched_groups):
    if not contains_keyword(text, SCRIPT_FALLBACK_KEYWORDS):
        return False
    matched = set(matched_groups or [])
    return bool(matched.intersection(PRIVILEGED_SCRIPT_FALLBACK_GROUPS))


def iter_helper_first_script_rules():
    return iter(HELPER_FIRST_SCRIPT_RULES)


def _matching_helper_first_rule(text, *, ignore_helper_gap=False):
    if (
        not ignore_helper_gap
        and has_explicit_helper_gap(text)
        and not prefers_bounded_helpers(text)
    ):
        return None
    script_first = is_script_first_authored_request(text)
    for rule in HELPER_FIRST_SCRIPT_RULES:
        if not contains_any_guard_term(text, rule["terms"]):
            continue
        if script_first and rule["code"] in SCRIPT_FIRST_ADVISORY_CODES:
            continue
        return rule
    return None


def _result_for_rule(rule):
    if not rule:
        return None
    recommended_tools = list(rule["recommended_tools"])
    return {
        "ok": True,
        "blocked": False,
        "code": rule["code"],
        "message": rule["message"],
        "requires_user_approval": False,
        "explicit_helper_gap_required": False,
        "recommended_tools": recommended_tools,
        "recommended_next_step": f"Consider {recommended_tools[0]} or another listed helper if it covers the edit.",
    }


def helper_first_script_advisory(text):
    return _result_for_rule(_matching_helper_first_rule(text))


def helper_first_script_guard(text):
    for rule in HELPER_FIRST_SCRIPT_RULES:
        if rule["code"] not in STRICT_HELPER_FIRST_SCRIPT_CODES:
            continue
        if not contains_any_guard_term(text, rule["terms"]):
            continue
        result = _result_for_rule(rule)
        result.update(
            {
                "ok": False,
                "blocked": True,
                "explicit_helper_gap_required": True,
                "recommended_next_step": f"Call {result['recommended_tools'][0]} or another listed helper before retrying draft_script.",
            }
        )
        return result
    return None


def register():
    pass


def unregister():
    pass
