{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sheet_flange_profile",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sheet_flange_profile.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sheet_flange_profile.json)

Commands \> sheet\_flange\_profile

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sheet_flange_profile.json)

## Native command JSON Schema

Makes a flange's profile sketch on the wall where the flange puts it (a flange\_wall construction plane and a sketch on it, at the marker, one undo step), or moves the plane of the profile the definition names onto the wall. Result: sketch, plane, added. Its reference: model\_reference \{"command": "sheet\_flange\_profile"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sheet_flange_profile" ` | Yes |  |  |
| ` def ` | ` object ` | Yes | A feature definition: its type and that type's fields. model\_reference \{"feature": "\<type\>"\} gives a type's fields and an example definition. |  |


### Structure: ` def `

- ` type ` — ` string ` (required in this object): The feature type; enum: ` ["sketch", "extrude", "fillet", "chamfer", "shell", "draft", "offset_face", "delete_face", "replace_face", "split_body", "split_face", "construction_plane", "construction_axis", "construction_point", "base", "revolve", "hole", "thread", "rectangular_pattern", "circular_pattern", "path_pattern", "mirror", "combine", "move", "align", "scale", "box", "cylinder", "sphere", "torus", "sweep", "loft", "pipe", "coil", "rib", "web", "component_from_bodies", "move_occurrence", "capture_position", "helix", "joint", "as_built_joint", "joint_origin", "rigid_group", "constraint_set", "placeholder", "pattern_at_points", "sheet_rules", "sheet_face", "sheet_flange", "sheet_bend", "sheet_fold", "sheet_corner_round", "sheet_corner_chamfer", "sheet_unfold", "sheet_refold", "sheet_cut", "remove_body", "sheet_corner_relief", "derive", "derived_part", "bound_length", "sheet_contour", "sheet_perforate", "sheet_convert", "motion_link", "emboss", "bounding_solid", "boundary_fill", "mesh_convert", "patch", "stitch", "thicken", "offset_surface", "ruled_surface", "extend_surface", "trim_surface", "untrim_surface", "unstitch", "reverse_normal", "blend_surface", "boundary_surface", "match_surface", "fair_surface", "plastic_rule", "boss", "lip", "groove", "snap_fit", "rest", "body_transfer", "gear", "move_face", "scale_pattern", "pulley", "printable_bearing", "dogbone", "mortise_tenon", "envelope", "intersection_curve", "spatial_sketch", "flex", "coordinate_system", "helix_curve", "form", "edge_frame", "fill_cavity", "press_pull", "finger_joint", "t_nut_slot", "flat_pack", "panelize", "mesh_decimate", "mesh_repair", "mesh_remove", "mesh_segment", "mesh_fit_surface", "cell_grid", "cone", "end_cap", "isoparametric_curve", "sheet_lofted_flange", "mesh_smooth", "mesh_combine", "mesh_offset", "mesh_align", "mesh_plane_cut", "wood_joint", "sheet_bead", "split_for_bed", "table_pattern", "shaft_spline", "midsurface", "weld", "kerf_cuts", "blend_curve", "sheet_contour_roll", "sheet_extend", "sheet_punch", "sheet_contour_flange", "sheet_corner_seam", "sheet_rip", "keep_pieces", "reference_faces", "reference_edges", "equation_curve", "router_edge", "curve_on_face", "offset_curve", "pocket_insert", "composite_curve", "print_regions", "curve_through_points", "measured_parameter", "knurl", "support_regions", "wrap_body", "tube", "thread_conversion", "sheet_bump_bend", "shaft_groove", "flatten", "infill_zones", "sheet_swept_flange", "wing", "bend_board", "flatten_board", "bend_again", "rebuild_surface", "silhouette_curve", "living_hinge", "sheet_jog", "wing_structure", "propeller", "linear_dimension", "radial_dimension", "frame_plate", "plate_cut", "cope", "fan", "rounding_radius", "remove_component"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sheet_flange_profile",
    "def": {
      "angle": 1.5,
      "body": "F3.b0",
      "boundary": {
        "curve": {
          "segment": "c2[c1,c3]",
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
        "value": 15
      },
      "position": "inside",
      "type": "sheet_flange"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a flange's profile sketch on the wall where the flange puts it (a flange_wall construction plane and a sketch on it, at the marker, one undo step), or moves the plane of the profile the definition names onto the wall. Result: sketch, plane, added. Its reference: model_reference {\"command\": \"sheet_flange_profile\"}.",
  "examples": [
    {
      "cmd": "sheet_flange_profile",
      "def": {
        "angle": 1.5,
        "body": "F3.b0",
        "boundary": {
          "curve": {
            "segment": "c2[c1,c3]",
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
          "value": 15
        },
        "position": "inside",
        "type": "sheet_flange"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "sheet_flange_profile"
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
    }
  },
  "required": [
    "cmd",
    "def"
  ],
  "title": "sheet_flange_profile",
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

### sheet_flange_profile

Makes a flange's profile sketch on the wall where the flange puts it (Edit
Profile in the Flange panel), or moves the plane of the profile a
definition names onto the wall. The sketch is the flange's `profile`
([sheet_flange](#sheet_flange), its profile sketch).

```json
{"cmd": "sheet_flange_profile",
 "def":{"type":"sheet_flange","body":"F3.b0",
        "boundary":{"panel":{"feature":"F3","slot":0},
                    "curve":{"type":"sketch","sketch":"F2","segment":"c2[c1,c3]"}},
        "angle":1.5707963267948966,"length":{"mode":"tangent","value":15},
        "position":"inside"}}
```

`def` is a `sheet_flange` definition as `add_feature` takes it (its values
may be expressions), read against the sheet at the timeline marker (while a
Flange is edited the marker stands just before it). The command adds a
hidden `flange_wall` construction plane on the wall and a sketch on it
(`Plane1`, `Sketch2`), both at the marker, before the flange, in one undo
step `Add Sketch2 as a flange's profile`. The sketch holds the wall the
flange's length and width give: a rectangle over the part of the boundary
the bend covers, its two corners on the bend line fixed there, its sides
vertical, its far side horizontal and its length along the wall a dimension
(a flange without a wall starts with 10 mm). A width from the middle that
passes the boundary's ends gives the wall as the flange builds it: the
side on the bend line over the boundary, and beside it
each overhang, stepped out at its root (the width's `root`, or the bend
relief's depth) and reaching past the end up to the wall's length; 8 lines
with both overhangs, 6 with one, each side but the one on the bend line
vertical or horizontal, the wall's length the distance from the bend line
to the far side. Unchanged, it gives the flange as it was. (An overhang
with a root of 0 runs along the bend line past the boundary, which a
profile does not take: such a sketch is refused until its overhangs are
stepped up from the bend line.)

For a `def` that has a `profile` already, the command makes that profile's
plane a `flange_wall` plane (a fixed plane of an older design) with its
stored frame where the definition's angle, radius and position put the
wall, in one undo step `Move Plane1 onto the flange's wall`; nothing when it
is such a plane there already. A sketch that is not on a fixed or
`flange_wall` plane of its own is refused. Once the flange is in the
timeline, the plane follows the flange as it is there.

Result: `{"sketch":"F5","plane":"F4","added":2}` (`added`: the features it
put before the flange, 0 when it moved the plane). The flange then names the
sketch: `"profile":"F5"`.
