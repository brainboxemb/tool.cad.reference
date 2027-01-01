{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_glue_flap",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_glue_flap.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_glue_flap.json)

Commands \> add\_glue\_flap

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_glue_flap.json)

## Native command JSON Schema

Adds a glue flap: a flange whose wall is a trapezoid, its ends slanting in by the taper, made from the flange's profile sketch, in one undo step (mitcad#1939). Result: uid, profile. Its reference: model\_reference \{"command": "add\_glue\_flap"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_glue_flap" ` | Yes |  |  |
| ` def ` | ` object ` | Yes | A feature definition: its type and that type's fields. model\_reference \{"feature": "\<type\>"\} gives a type's fields and an example definition. |  |
| ` inset ` | ` number ` | No | How far the flap keeps in from each end of the edge, mm; 0 when left out | minimum: ` 0 ` |
| ` taper ` | ` number ` | No | How far each end slants in, degrees; 15 when left out | minimum: ` 0 `; maximum: ` 60 ` |


### Structure: ` def `

- ` type ` — ` string ` (required in this object): The feature type; enum: ` ["sketch", "extrude", "fillet", "chamfer", "shell", "draft", "offset_face", "delete_face", "replace_face", "split_body", "split_face", "construction_plane", "construction_axis", "construction_point", "base", "revolve", "hole", "thread", "rectangular_pattern", "circular_pattern", "path_pattern", "mirror", "combine", "move", "align", "scale", "box", "cylinder", "sphere", "torus", "sweep", "loft", "pipe", "coil", "rib", "web", "component_from_bodies", "move_occurrence", "capture_position", "helix", "joint", "as_built_joint", "joint_origin", "rigid_group", "constraint_set", "placeholder", "pattern_at_points", "sheet_rules", "sheet_face", "sheet_flange", "sheet_bend", "sheet_fold", "sheet_corner_round", "sheet_corner_chamfer", "sheet_unfold", "sheet_refold", "sheet_cut", "remove_body", "sheet_corner_relief", "derive", "derived_part", "bound_length", "sheet_contour", "sheet_perforate", "sheet_convert", "motion_link", "emboss", "bounding_solid", "boundary_fill", "mesh_convert", "patch", "stitch", "thicken", "offset_surface", "ruled_surface", "extend_surface", "trim_surface", "untrim_surface", "unstitch", "reverse_normal", "blend_surface", "boundary_surface", "match_surface", "fair_surface", "plastic_rule", "boss", "lip", "groove", "snap_fit", "rest", "body_transfer", "gear", "move_face", "scale_pattern", "pulley", "printable_bearing", "dogbone", "mortise_tenon", "envelope", "intersection_curve", "spatial_sketch", "flex", "coordinate_system", "helix_curve", "form", "edge_frame", "fill_cavity", "press_pull", "finger_joint", "t_nut_slot", "flat_pack", "panelize", "mesh_decimate", "mesh_repair", "mesh_remove", "mesh_segment", "mesh_fit_surface", "cell_grid", "cone", "end_cap", "isoparametric_curve", "sheet_lofted_flange", "mesh_smooth", "mesh_combine", "mesh_offset", "mesh_align", "mesh_plane_cut", "wood_joint", "sheet_bead", "split_for_bed", "table_pattern", "shaft_spline", "midsurface", "weld", "kerf_cuts", "blend_curve", "sheet_contour_roll", "sheet_extend", "sheet_punch", "sheet_contour_flange", "sheet_corner_seam", "sheet_rip", "keep_pieces", "reference_faces", "reference_edges", "equation_curve", "router_edge", "curve_on_face", "offset_curve", "pocket_insert", "composite_curve", "print_regions", "curve_through_points", "measured_parameter", "knurl", "support_regions", "wrap_body", "tube", "thread_conversion", "sheet_bump_bend", "shaft_groove", "flatten", "infill_zones", "sheet_swept_flange", "wing", "bend_board", "flatten_board", "bend_again", "rebuild_surface", "silhouette_curve", "living_hinge", "sheet_jog", "wing_structure", "propeller", "linear_dimension", "radial_dimension", "frame_plate", "plate_cut", "cope", "fan", "rounding_radius", "remove_component"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_glue_flap",
    "def": {
      "angle": 1.5,
      "body": "F3.b0",
      "boundary": {
        "curve": {
          "segment": "c6[c5,c7]",
          "sketch": "F2",
          "type": "sketch"
        },
        "panel": {
          "feature": "F3",
          "slot": 0
        }
      },
      "length": {
        "mode": "tangent",
        "value": 30
      },
      "position": "inside",
      "type": "sheet_flange"
    },
    "taper": 15
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a glue flap: a flange whose wall is a trapezoid, its ends slanting in by the taper, made from the flange's profile sketch, in one undo step (mitcad#1939). Result: uid, profile. Its reference: model_reference {\"command\": \"add_glue_flap\"}.",
  "examples": [
    {
      "cmd": "add_glue_flap",
      "def": {
        "angle": 1.5,
        "body": "F3.b0",
        "boundary": {
          "curve": {
            "segment": "c6[c5,c7]",
            "sketch": "F2",
            "type": "sketch"
          },
          "panel": {
            "feature": "F3",
            "slot": 0
          }
        },
        "length": {
          "mode": "tangent",
          "value": 30
        },
        "position": "inside",
        "type": "sheet_flange"
      },
      "taper": 15
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_glue_flap"
    },
    "def": {
      "description": "A feature definition: its type and that type's fields. model_reference {\"feature\": \"<type>\"} gives a type's fields and an example definition.",
      "properties": {
        "type": {
          "description": "The feature type",
          "enum": [
            "sketch",
            "extrude",
            "fillet",
            "chamfer",
            "shell",
            "draft",
            "offset_face",
            "delete_face",
            "replace_face",
            "split_body",
            "split_face",
            "construction_plane",
            "construction_axis",
            "construction_point",
            "base",
            "revolve",
            "hole",
            "thread",
            "rectangular_pattern",
            "circular_pattern",
            "path_pattern",
            "mirror",
            "combine",
            "move",
            "align",
            "scale",
            "box",
            "cylinder",
            "sphere",
            "torus",
            "sweep",
            "loft",
            "pipe",
            "coil",
            "rib",
            "web",
            "component_from_bodies",
            "move_occurrence",
            "capture_position",
            "helix",
            "joint",
            "as_built_joint",
            "joint_origin",
            "rigid_group",
            "constraint_set",
            "placeholder",
            "pattern_at_points",
            "sheet_rules",
            "sheet_face",
            "sheet_flange",
            "sheet_bend",
            "sheet_fold",
            "sheet_corner_round",
            "sheet_corner_chamfer",
            "sheet_unfold",
            "sheet_refold",
            "sheet_cut",
            "remove_body",
            "sheet_corner_relief",
            "derive",
            "derived_part",
            "bound_length",
            "sheet_contour",
            "sheet_perforate",
            "sheet_convert",
            "motion_link",
            "emboss",
            "bounding_solid",
            "boundary_fill",
            "mesh_convert",
            "patch",
            "stitch",
            "thicken",
            "offset_surface",
            "ruled_surface",
            "extend_surface",
            "trim_surface",
            "untrim_surface",
            "unstitch",
            "reverse_normal",
            "blend_surface",
            "boundary_surface",
            "match_surface",
            "fair_surface",
            "plastic_rule",
            "boss",
            "lip",
            "groove",
            "snap_fit",
            "rest",
            "body_transfer",
            "gear",
            "move_face",
            "scale_pattern",
            "pulley",
            "printable_bearing",
            "dogbone",
            "mortise_tenon",
            "envelope",
            "intersection_curve",
            "spatial_sketch",
            "flex",
            "coordinate_system",
            "helix_curve",
            "form",
            "edge_frame",
            "fill_cavity",
            "press_pull",
            "finger_joint",
            "t_nut_slot",
            "flat_pack",
            "panelize",
            "mesh_decimate",
            "mesh_repair",
            "mesh_remove",
            "mesh_segment",
            "mesh_fit_surface",
            "cell_grid",
            "cone",
            "end_cap",
            "isoparametric_curve",
            "sheet_lofted_flange",
            "mesh_smooth",
            "mesh_combine",
            "mesh_offset",
            "mesh_align",
            "mesh_plane_cut",
            "wood_joint",
            "sheet_bead",
            "split_for_bed",
            "table_pattern",
            "shaft_spline",
            "midsurface",
            "weld",
            "kerf_cuts",
            "blend_curve",
            "sheet_contour_roll",
            "sheet_extend",
            "sheet_punch",
            "sheet_contour_flange",
            "sheet_corner_seam",
            "sheet_rip",
            "keep_pieces",
            "reference_faces",
            "reference_edges",
            "equation_curve",
            "router_edge",
            "curve_on_face",
            "offset_curve",
            "pocket_insert",
            "composite_curve",
            "print_regions",
            "curve_through_points",
            "measured_parameter",
            "knurl",
            "support_regions",
            "wrap_body",
            "tube",
            "thread_conversion",
            "sheet_bump_bend",
            "shaft_groove",
            "flatten",
            "infill_zones",
            "sheet_swept_flange",
            "wing",
            "bend_board",
            "flatten_board",
            "bend_again",
            "rebuild_surface",
            "silhouette_curve",
            "living_hinge",
            "sheet_jog",
            "wing_structure",
            "propeller",
            "linear_dimension",
            "radial_dimension",
            "frame_plate",
            "plate_cut",
            "cope",
            "fan",
            "rounding_radius",
            "remove_component"
          ],
          "type": "string"
        }
      },
      "required": [
        "type"
      ],
      "type": "object",
      "x-mitcad-reference": "model_reference {\"feature\": \"<type>\"}"
    },
    "inset": {
      "description": "How far the flap keeps in from each end of the edge, mm; 0 when left out",
      "minimum": 0,
      "type": "number"
    },
    "taper": {
      "description": "How far each end slants in, degrees; 15 when left out",
      "maximum": 60,
      "minimum": 0,
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "def"
  ],
  "title": "add_glue_flap",
  "type": "object",
  "x-mitcad-restrictions": [
    "def is a sheet_flange definition (model_reference {\"feature\": \"sheet_flange\"}).",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

### add_glue_flap

A **Glue Flap** is a Flange whose wall is tapered, as glue flaps are:

```json
{"cmd": "add_glue_flap","taper":15,"inset":2,"def":{"type":"sheet_flange","body":"F3.b0",
 "boundary":{"panel":{"feature":"F3","slot":0},"curve":{"type":"sketch","sketch":"F2","segment":"c6[c5,c7]"}},
 "angle":1.5707963267948966,"length":{"mode":"tangent","value":30},"position":"inside"}}
```

`def` is a [sheet_flange](#sheet_flange) definition. `add_glue_flap` makes
the flange's profile sketch on its wall
([sheet_flange_profile](#sheet_flange_profile)), turns its rectangle into a
trapezoid (its root along the edge `inset`, default 0, in from each end,
its sides slanting in by `taper` degrees, default 15, 0 to 60) and adds the
flange with that `profile`, one undo step "Glue Flap". The answer has the
flange's `uid` and its `profile`. A taper and inset that leave no flap are
refused in words; a refused glue flap leaves nothing, not its profile's
plane and sketch either. In the application, Glue Flap is offered for
board only ([sheet_process](#sheet_process)).

Tests: `cli.sheet_glue_flap` (OCCT).
