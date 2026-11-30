{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "add_glue_flap",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/add_glue_flap.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/add_glue_flap.json)

Sheet process profiles \> Standard boxes

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/add_glue_flap.json)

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

- ` type ` — ` string ` (required in this object): The feature type; enum: ` ["sketch", "extrude", "fillet", "chamfer", "shell", "draft", "offset_face", "delete_face", "replace_face", "split_body", "split_face", "construction_plane", "construction_axis", "construction_point", "base", "revolve", "hole", "thread", "rectangular_pattern", "circular_pattern", "path_pattern", "mirror", "combine", "move", "align", "scale", "box", "cylinder", "sphere", "torus", "sweep", "loft", "pipe", "coil", "rib", "web", "component_from_bodies", "move_occurrence", "capture_position", "helix", "joint", "as_built_joint", "joint_origin", "rigid_group", "constraint_set", "placeholder", "pattern_at_points", "sheet_rules", "sheet_face", "sheet_flange", "sheet_bend", "sheet_fold", "sheet_corner_round", "sheet_corner_chamfer", "sheet_unfold", "sheet_refold", "sheet_cut", "remove_body", "sheet_corner_relief", "derive", "derived_part", "bound_length", "sheet_contour", "sheet_perforate", "sheet_convert", "motion_link", "emboss", "bounding_solid", "boundary_fill", "mesh_convert", "patch", "stitch", "thicken", "offset_surface", "ruled_surface", "extend_surface", "trim_surface", "untrim_surface", "unstitch", "reverse_normal", "blend_surface", "boundary_surface", "match_surface", "fair_surface", "plastic_rule", "boss", "lip", "groove", "snap_fit", "rest", "body_transfer", "gear", "move_face", "scale_pattern", "pulley", "printable_bearing", "dogbone", "mortise_tenon", "envelope", "intersection_curve", "spatial_sketch", "flex", "coordinate_system", "helix_curve", "form", "edge_frame", "fill_cavity", "press_pull", "finger_joint", "t_nut_slot", "flat_pack", "panelize", "mesh_decimate", "mesh_repair", "mesh_remove", "mesh_segment", "mesh_fit_surface", "cone"] `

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
            "cone"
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

### Standard boxes

```json
{"cmd":"add_standard_box","style":"fefco_0201","length":300,"width":200,"height":150,
 "board":"c_flute"}
```

A board box of a standard style from its options (`sheet_process.rs`):
board rules (`process` `board`, a measured `bend_deduction`), the blank's
outline as a sketch, its creases as another, a Face of the blank and a
Fold at every crease, and the Flat Pattern item; one undo step "Standard
Box". The answer names the `rules`, `outline`, `creases`, `face`, `body`
and `folds`. `length`, `width` and `height` are inside sizes, mm. The board
is `board`, one of `sheet_process`'s `boards` (folding carton 0.5 mm, E, B,
C flute and BC double wall corrugated board, corrugated polypropylene 3, 4
and 5 mm), whose thickness, flute and crease deduction are taken unless
`thickness`, `flute` or `deduction` are given (the deductions are starting
values: calibrate them from a folded sample); without a board, `thickness`
is needed and the deduction defaults to the thickness. `radius` (the
creases' inside radius) defaults to an eighth of the thickness,
`glue_flap` to 30 mm, `tuck` to a third of the height, at most 20 mm.
`"folded": false` leaves the blank flat with its creases.

Styles: `fefco_0201`, the regular slotted box (four flaps at each end,
each half the width deep less the thickness); `ecma_a20`, the reverse tuck
end carton (a closing panel with its tuck at the top of one long side and
at the bottom of the other, dust flaps on the short sides: its tuck and
lock flaps). The blank (`blank`): the four side panels along x (short,
long, short, long) and the glue flap after the last; creases fold at their
middle, so two creases are a wall's straight plus one allowance apart; the
long panels' end creases lie a thickness further out than the short
panels', so their flaps fold over the short panels'; the glue flap folds
under the first panel's free edge and touches it inside; slots between
the flaps are a thickness wider than the creases' strips. The folds run:
the short panels' flaps, then the long panels' (a stack outermost first,
tucks before their closing panels), the glue flap, then the walls from the
far end, so that each crease lies on the flat remainder of the blank's
panel when it folds and no earlier bend's seam lies past a crease outside
its ends (a fold refuses that). The slots reach half a crease strip into
the band, and the walls' creases run past the blank at both ends, through
the slots, so the whole side past a wall's crease folds with it. Sheets
that lie against each other in the folded box keep a seam gap (a tenth of
the thickness, at least 0.05 mm), since a sheet body holds no two walls
touching over a face: the long panels' flaps over the short panels', the
glue flap inside the first panel, a tuck inside its wall. The first
panel's flaps keep half a slot off its free edge, the glue flap and its
crease a thickness clear of the flaps' creases, and a tuck end's dust flaps
clear of the tucks. Flaps that touch each other or a panel
(the glue flap, a tuck inside the opposite wall) build: `cli.sheet_board_box`
and `cli.sheet_board_polypropylene` fold and unfold both styles. Its options
are kept in its rules (`standard_box`: style, sizes, board and the rest but
`folded` and `component`), so the box is a part with options:

```json
{"cmd":"edit_standard_box","rules":"F1","height":200}
```

`edit_standard_box` makes the box's rules, blank outline and creases again
from its options with those given changed (null takes an option away),
one undo step "Edit Standard Box"; its Face and Folds name the same curves
and follow. Options that change the blank's shape (another style) are
refused: "these options change the shape of the box's blank: make the box
again". With `"component": true`, `add_standard_box` makes the box in a new
component of its own, activated (`FEFCO 0201 Box`, `ECMA A20 Carton`): a
part to save into a library; the answer names it as `component`.

A **Glue Flap** is a Flange whose wall is tapered, as glue flaps are:

```json
{"cmd":"add_glue_flap","taper":15,"inset":2,"def":{"type":"sheet_flange","body":"F3.b0",
 "boundary":{"panel":{"feature":"F3","slot":0},"curve":{"type":"sketch","sketch":"F2","segment":"c6[c5,c7]"}},
 "angle":1.5707963267948966,"length":{"mode":"tangent","value":30},"position":"inside"}}
```

`add_glue_flap` makes the flange's profile sketch on its wall
(`sheet_flange_profile`), turns its rectangle into a trapezoid (its root
along the edge `inset`, default 0, in from each end, its sides slanting in
by `taper` degrees, default 15, 0 to 60) and adds the flange with that
`profile`, one undo step "Glue Flap"; the answer has the flange's `uid` and
its `profile`. A taper and inset that leave no flap are refused in words.
OCCT: `cli.sheet_glue_flap`; a **reverse crease** is a fold whose inside is on the
sheet's back: its crease row is matched as `inner`/`outer` by its side, and
the die line writes it on `CREASE_REVERSE`.
