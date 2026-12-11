{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sheet_flange_profile",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sheet_flange_profile.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sheet_flange_profile.json)

Folded sheet features \> A flange's profile sketch

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sheet_flange_profile.json)

## Native command JSON Schema

Makes a flange's profile sketch on the wall where the flange puts it (a flange\_wall construction plane and a sketch on it, at the marker, one undo step), or moves the plane of the profile the definition names onto the wall. Result: sketch, plane, added. Its reference: model\_reference \{"command": "sheet\_flange\_profile"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sheet_flange_profile" ` | Yes |  |  |
| ` def ` | ` object ` | Yes | A feature definition: its type and that type's fields. model\_reference \{"feature": "\<type\>"\} gives a type's fields and an example definition. |  |


### Structure: ` def `

- ` type ` — ` string ` (required in this object): The feature type; enum: ` ["sketch", "extrude", "fillet", "chamfer", "shell", "draft", "offset_face", "delete_face", "replace_face", "split_body", "split_face", "construction_plane", "construction_axis", "construction_point", "base", "revolve", "hole", "thread", "rectangular_pattern", "circular_pattern", "path_pattern", "mirror", "combine", "move", "align", "scale", "box", "cylinder", "sphere", "torus", "sweep", "loft", "pipe", "coil", "rib", "web", "component_from_bodies", "move_occurrence", "capture_position", "helix", "joint", "as_built_joint", "joint_origin", "rigid_group", "constraint_set", "placeholder", "pattern_at_points", "sheet_rules", "sheet_face", "sheet_flange", "sheet_bend", "sheet_fold", "sheet_corner_round", "sheet_corner_chamfer", "sheet_unfold", "sheet_refold", "sheet_cut", "remove_body", "sheet_corner_relief", "derive", "derived_part", "bound_length", "sheet_contour", "sheet_perforate", "sheet_convert", "motion_link", "emboss", "bounding_solid", "boundary_fill", "mesh_convert", "patch", "stitch", "thicken", "offset_surface", "ruled_surface", "extend_surface", "trim_surface", "untrim_surface", "unstitch", "reverse_normal", "blend_surface", "boundary_surface", "match_surface", "fair_surface", "plastic_rule", "boss", "lip", "groove", "snap_fit", "rest", "body_transfer", "gear", "move_face", "scale_pattern", "pulley", "printable_bearing", "dogbone", "mortise_tenon", "envelope", "intersection_curve", "spatial_sketch", "flex", "coordinate_system", "helix_curve", "form", "edge_frame", "fill_cavity", "press_pull", "finger_joint", "t_nut_slot", "flat_pack", "panelize", "mesh_decimate", "mesh_repair", "mesh_remove", "mesh_segment", "mesh_fit_surface", "cell_grid", "cone", "end_cap", "isoparametric_curve", "sheet_lofted_flange", "mesh_smooth", "mesh_combine", "mesh_offset", "mesh_align", "mesh_plane_cut", "wood_joint", "sheet_bead", "split_for_bed", "table_pattern", "shaft_spline", "midsurface", "weld", "kerf_cuts", "blend_curve", "sheet_contour_roll", "sheet_extend", "sheet_punch", "sheet_contour_flange", "sheet_corner_seam", "sheet_rip", "keep_pieces", "reference_faces", "reference_edges", "equation_curve", "router_edge", "curve_on_face", "offset_curve", "pocket_insert", "composite_curve", "print_regions"] `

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
            "print_regions"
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

### A flange's profile sketch

A `sheet_flange` may take `profile`, a sketch before it whose closed
region on the bend line is the wall's outline instead of the rectangle of
`length`, `offsets` and `width` (GitHub mitcad/Mitcad#237). The sketch is
read in the wall's own sketch frame: its origin on the wall's root line
(the bend's moving tangent line) at the middle of the selected boundary,
`x` along that line (against the boundary's canonical axial direction
`e`) and `y` along the wall away from the bend, on the wall's front
surface. Its `x` axis is the bend line:

- the wall is the one region of the sketch with a straight side on the
  bend line and its material above it (holes in it stay holes; regions
  away from the line are not used). That side, drawn by one line or by
  several in a row, is the bend's span: it lies within the boundary
  (from `-L/2` to `L/2` for a boundary `L` long), and the flange's
  `offsets` are where it leaves the boundary free, with the reliefs a
  flange with offsets gets;
- the rest of the outline may slant, taper, curve (lines, arcs, circles,
  ellipses and splines) or pass the boundary's ends beside the bend (an
  overhang, as a width from the middle makes one; it starts at the bend's
  moving tangent line);
- the outline's curves name the wall's edges (`{"type":"sketch",
  "sketch":"F5","segment":…}`), its side on the bend line is the flange's
  generated curve 53, as the rectangular wall's root.

The flange keeps one bend: a `profile` takes no `offsets`, `width`, `hem`
or `corner` (refused in words), and its `length` is not used. A region
across the bend line, none or more than one with a side on it, a side on
the line in more than one place, or one past the boundary's ends is
refused in words without ids, as `The flange's profile crosses the bend
line; the wall's outline must stay on the wall's side of it.` Editing the
sketch updates the flange, Unfold and the Flat Pattern; the profile's 2D
outline is used wherever the sketch lies.

The profile sketch's plane follows the wall (mitcad#1776, GitHub
mitcad/Mitcad#310): `sheet_flange_profile` puts it on a construction
plane of the type `flange_wall`, which is the wall's sketch frame above,
worked out again at every recompute from the sheet before the plane and
the boundary, angle, radius and position of the flange whose `profile`
is a sketch on it (the first such flange in the timeline). After the
sheet's edge moves (a base sketch's dimension changed) or the flange's
angle, radius or position changes, the sketch lies on the wall when it is
opened and shown; its curves stay where they are in the wall's frame.
Until a flange names the sketch (while a new flange's profile is drawn)
the plane is the frame stored with it. A design from an earlier version
whose profile sketch lies on a fixed construction plane of its own (one
no other feature refers to) gets the `flange_wall` plane when it is
opened, with the same frame, so nothing moves in the wall's frame. A
flange whose sketch the user put on another plane, and that no longer
lies on its wall, warns `The flange's profile sketch no longer lies on
its wall; Edit Profile in the Flange panel puts it back there.`

```json
{"cmd":"sheet_flange_profile",
 "def":{"type":"sheet_flange","body":"F3.b0",
        "boundary":{"panel":{"feature":"F3","slot":0},
                    "curve":{"type":"sketch","sketch":"F2","segment":"c2[c1,c3]"}},
        "angle":1.5707963267948966,"length":{"mode":"tangent","value":15},
        "position":"inside"}}
```

`sheet_flange_profile` makes a flange's profile sketch from its
definition `def` (as `add_feature` takes it; its values may be
expressions), read against the sheet at the timeline marker (while a
Flange is edited the marker stands just before it): a hidden
`flange_wall` construction plane on the wall and a sketch on it
(`Plane1`, `Sketch2`),
both at the marker, before the flange, in one undo step `Add Sketch2 as a
flange's profile`. The sketch holds the wall the flange's length and width
give now: a rectangle over the part of the boundary the bend covers (an
overhang past the boundary's ends is left to the sketch), its two corners
on the bend line fixed there, its sides vertical, its far side horizontal
and its length along the wall a dimension (a flange without a wall starts
with 10 mm). For a `def` that has a `profile` already, the command makes
that profile's plane a `flange_wall` plane (a fixed plane of an earlier
design) with its stored frame where the definition's angle, radius and
position put the wall (`Move Plane1 onto the flange's wall`; nothing
when it is such a plane there already; a sketch that is not on a fixed or
`flange_wall` plane of its own is refused). Once the flange is in the
timeline, the plane follows the flange as it is there. It answers `{"sketch":"F5","plane":"F4","added":2}` (`added`:
the features it put before the flange, 0 when it moved the plane). The
flange then names the sketch: `"profile":"F5"`.


### Sheet process profiles > Standard boxes

`add_glue_flap` makes the flange's profile sketch on its wall
(`sheet_flange_profile`), turns its rectangle into a trapezoid (its root
along the edge `inset`, default 0, in from each end, its sides slanting in
by `taper` degrees, default 15, 0 to 60) and adds the flange with that
`profile`, one undo step "Glue Flap"; the answer has the flange's `uid` and
its `profile`. A taper and inset that leave no flap are refused in words;
a refused glue flap leaves nothing, not its profile's plane and sketch
either (mitcad#2527).
OCCT: `cli.sheet_glue_flap`; a **reverse crease** is a fold whose inside is on the
sheet's back: its crease row is matched as `inner`/`outer` by its side, and
the die line writes it on `CREASE_REVERSE`.
