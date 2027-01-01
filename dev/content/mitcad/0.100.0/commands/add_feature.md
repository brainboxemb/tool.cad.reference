{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_feature",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_feature.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_feature.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_feature.json)

## Native command JSON Schema

Adds a feature at the timeline marker (or after/index) and recomputes. Result: uid, name, parameters created. Its reference: model\_reference \{"command": "add\_feature"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_feature" ` | Yes |  |  |
| ` def ` | ` object ` | Yes | A feature definition: its type and that type's fields. model\_reference \{"feature": "\<type\>"\} gives a type's fields and an example definition. |  |
| ` after ` | ` string ` | No | Inserted just after this feature instead of at the marker | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` component ` | ` string ` | No | The component (uid or name) it goes into; the active component when left out |  |
| ` display_offset ` | ` array \| null ` | No | A construction plane's drawing moved from where it is fitted, mm along the plane's x and y axes, in the same undo step | minItems: ` 2 `; maxItems: ` 2 ` |
| ` display_size ` | ` number \| array \| null ` | No | A construction plane's square side (or \[width, height\]) or axis's length as drawn, mm, set in the same undo step; null or left out: drawn fitted to what it is made from | maximum: ` 1000000 `; exclusiveMinimum: ` 0 `; minItems: ` 2 `; maxItems: ` 2 ` |
| ` fit_faces ` | ` boolean ` | No | A thread whose faces do not fit it gets them fitted in the same undo step | default: ` false ` |
| ` index ` | ` integer ` | No | Inserted at this timeline position (the number of features before it) instead of at the marker | minimum: ` 0 ` |
| ` name ` | ` string ` | No | The feature's name; default the type's next name (Extrude1) |  |
| ` name_by_kind ` | ` boolean ` | No | A joint or motion link without a name is named after its type (Revolute1, RackPinion1) instead of Joint1 or MotionLink1; ignored for other features | default: ` false ` |
| ` pieces ` | ` array ` of (` object `) | No | With uid: what the feature remembers of the pieces of its splits, as the design file keeps it (an exported script's split pieces keep their ids) |  |
| ` placement_sketch ` | ` array ` of (` object `) | No | A hole only: the places of its holes on one face of a body (each like a hole's at placement: \{"face": \{"body", "face"\}, "edge1", "offset1", "edge2", "offset2"\}); a sketch on that face is added with a point at each place and its two distances as dimensions to the edges projected into it, and the hole on every point of that sketch, in one undo step (the reply names the sketch). Not with uid, after, index or fit\_faces | minItems: ` 1 ` |
| ` screen_size ` | ` boolean ` | No | A construction plane or axis drawn at a size on the screen whatever the zoom (Keep Screen Size), set in the same undo step | default: ` false ` |
| ` shared ` | ` string ` | No | With fit\_faces: change a named parameter used elsewhere too (parameter) or give the dimension its own value (own) | enum: ` ["parameter", "own"] ` |
| ` uid ` | ` string ` | No | The feature's uid instead of the next one (an exported script keeps its features' uids); refused when a feature has it, not with fit\_faces | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` def `

- ` type ` — ` string ` (required in this object): The feature type; enum: ` ["sketch", "extrude", "fillet", "chamfer", "shell", "draft", "offset_face", "delete_face", "replace_face", "split_body", "split_face", "construction_plane", "construction_axis", "construction_point", "base", "revolve", "hole", "thread", "rectangular_pattern", "circular_pattern", "path_pattern", "mirror", "combine", "move", "align", "scale", "box", "cylinder", "sphere", "torus", "sweep", "loft", "pipe", "coil", "rib", "web", "component_from_bodies", "move_occurrence", "capture_position", "helix", "joint", "as_built_joint", "joint_origin", "rigid_group", "constraint_set", "placeholder", "pattern_at_points", "sheet_rules", "sheet_face", "sheet_flange", "sheet_bend", "sheet_fold", "sheet_corner_round", "sheet_corner_chamfer", "sheet_unfold", "sheet_refold", "sheet_cut", "remove_body", "sheet_corner_relief", "derive", "derived_part", "bound_length", "sheet_contour", "sheet_perforate", "sheet_convert", "motion_link", "emboss", "bounding_solid", "boundary_fill", "mesh_convert", "patch", "stitch", "thicken", "offset_surface", "ruled_surface", "extend_surface", "trim_surface", "untrim_surface", "unstitch", "reverse_normal", "blend_surface", "boundary_surface", "match_surface", "fair_surface", "plastic_rule", "boss", "lip", "groove", "snap_fit", "rest", "body_transfer", "gear", "move_face", "scale_pattern", "pulley", "printable_bearing", "dogbone", "mortise_tenon", "envelope", "intersection_curve", "spatial_sketch", "flex", "coordinate_system", "helix_curve", "form", "edge_frame", "fill_cavity", "press_pull", "finger_joint", "t_nut_slot", "flat_pack", "panelize", "mesh_decimate", "mesh_repair", "mesh_remove", "mesh_segment", "mesh_fit_surface", "cell_grid", "cone", "end_cap", "isoparametric_curve", "sheet_lofted_flange", "mesh_smooth", "mesh_combine", "mesh_offset", "mesh_align", "mesh_plane_cut", "wood_joint", "sheet_bead", "split_for_bed", "table_pattern", "shaft_spline", "midsurface", "weld", "kerf_cuts", "blend_curve", "sheet_contour_roll", "sheet_extend", "sheet_punch", "sheet_contour_flange", "sheet_corner_seam", "sheet_rip", "keep_pieces", "reference_faces", "reference_edges", "equation_curve", "router_edge", "curve_on_face", "offset_curve", "pocket_insert", "composite_curve", "print_regions", "curve_through_points", "measured_parameter", "knurl", "support_regions", "wrap_body", "tube", "thread_conversion", "sheet_bump_bend", "shaft_groove", "flatten", "infill_zones", "sheet_swept_flange", "wing", "bend_board", "flatten_board", "bend_again", "rebuild_surface", "silhouette_curve", "living_hinge", "sheet_jog", "wing_structure", "propeller", "linear_dimension", "radial_dimension", "frame_plate", "plate_cut", "cope", "fan", "rounding_radius", "remove_component"] `

### Structure: ` display_offset `

- ` Array item ` — ` number `

### Structure: ` display_size `

- ` Array item ` — ` number `: maximum: ` 1000000 `; exclusiveMinimum: ` 0 `

### Structure: ` pieces `

- ` Array item ` — ` object `

### Structure: ` placement_sketch `

- ` Array item ` — ` object `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_feature",
    "def": {
      "extent": {
        "distance": 20,
        "type": "distance"
      },
      "operation": "new_body",
      "profiles": [
        {
          "region": "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}",
          "sketch": "F1"
        }
      ],
      "type": "extrude"
    },
    "name": "Base"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a feature at the timeline marker (or after/index) and recomputes. Result: uid, name, parameters created. Its reference: model_reference {\"command\": \"add_feature\"}.",
  "examples": [
    {
      "cmd": "add_feature",
      "def": {
        "extent": {
          "distance": 20,
          "type": "distance"
        },
        "operation": "new_body",
        "profiles": [
          {
            "region": "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}",
            "sketch": "F1"
          }
        ],
        "type": "extrude"
      },
      "name": "Base"
    }
  ],
  "properties": {
    "after": {
      "description": "Inserted just after this feature instead of at the marker",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "cmd": {
      "const": "add_feature"
    },
    "component": {
      "description": "The component (uid or name) it goes into; the active component when left out",
      "type": "string"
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
    "display_offset": {
      "description": "A construction plane's drawing moved from where it is fitted, mm along the plane's x and y axes, in the same undo step",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
        "null"
      ]
    },
    "display_size": {
      "description": "A construction plane's square side (or [width, height]) or axis's length as drawn, mm, set in the same undo step; null or left out: drawn fitted to what it is made from",
      "exclusiveMinimum": 0,
      "items": {
        "exclusiveMinimum": 0,
        "maximum": 1000000,
        "type": "number"
      },
      "maxItems": 2,
      "maximum": 1000000,
      "minItems": 2,
      "type": [
        "number",
        "array",
        "null"
      ]
    },
    "fit_faces": {
      "default": false,
      "description": "A thread whose faces do not fit it gets them fitted in the same undo step",
      "type": "boolean"
    },
    "index": {
      "description": "Inserted at this timeline position (the number of features before it) instead of at the marker",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "The feature's name; default the type's next name (Extrude1)",
      "type": "string"
    },
    "name_by_kind": {
      "default": false,
      "description": "A joint or motion link without a name is named after its type (Revolute1, RackPinion1) instead of Joint1 or MotionLink1; ignored for other features",
      "type": "boolean"
    },
    "pieces": {
      "description": "With uid: what the feature remembers of the pieces of its splits, as the design file keeps it (an exported script's split pieces keep their ids)",
      "items": {
        "type": "object"
      },
      "type": "array"
    },
    "placement_sketch": {
      "description": "A hole only: the places of its holes on one face of a body (each like a hole's at placement: {\"face\": {\"body\", \"face\"}, \"edge1\", \"offset1\", \"edge2\", \"offset2\"}); a sketch on that face is added with a point at each place and its two distances as dimensions to the edges projected into it, and the hole on every point of that sketch, in one undo step (the reply names the sketch). Not with uid, after, index or fit_faces",
      "items": {
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    },
    "screen_size": {
      "default": false,
      "description": "A construction plane or axis drawn at a size on the screen whatever the zoom (Keep Screen Size), set in the same undo step",
      "type": "boolean"
    },
    "shared": {
      "description": "With fit_faces: change a named parameter used elsewhere too (parameter) or give the dimension its own value (own)",
      "enum": [
        "parameter",
        "own"
      ],
      "type": "string"
    },
    "uid": {
      "description": "The feature's uid instead of the next one (an exported script keeps its features' uids); refused when a feature has it, not with fit_faces",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "def"
  ],
  "title": "add_feature",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `add_feature` | `def`, `name` (optional), `component` (optional: a component's uid or name; the active component when left out), `after` or `index` (optional: where in the timeline, see [Adding a feature mid-timeline](#adding-a-feature-mid-timeline)); `fit_faces` and `shared` (a thread, at the marker: its faces fitted to it in the same undo step, [Fitting the face to the thread](holes-machine-elements.md#fitting-the-face-to-the-thread)); `uid` (optional: the feature's uid instead of the next one, refused when a feature has it; counting goes on after the larger of the two, [Scripts from the timeline](#scripts-from-the-timeline)); `pieces` (optional, with `uid`: what the feature remembers of the pieces of its splits, as the design file's `split_pieces`); `display_size` (optional, mm: a `construction_plane`'s (one side or `[width, height]`) or `construction_axis`'s drawn size, greater than 0 and at most 1 000 000; left out or null: none), `display_offset` (optional, `[x, y]` mm: how far a `construction_plane`'s drawing is moved) and `screen_size` (optional, true: Keep Screen Size; refused on another feature type before anything is added, [A construction plane's or axis's display size with its feature](construction-measure.md#display-size-and-keep-screen-size)) | `uid`, `name`, `parameters` (created); with `fit_faces` `fitted` and `fit_left`; for New Bodies and New Components `areas` ([what each area made](solid-features.md#new-bodies-and-new-components)); for a new-component operation placed beside a component that takes no components `placed_in`, `instead_of`, `placement_warning` ([Design policy](#design-policy)); one undo step, the display size in it |

## Values

- A driven dimension's `reference` in a sketch definition (`add_feature`,
  `edit_feature`: `{"type": "length", "line": "c1", "driven": true,
  "reference": "height"}`) names its reference parameter: the
  sketch's own reference keeps it; a user parameter becomes the sketch's
  reference (its expression its value until the sketch measures it, the
  reference's comment when it had none), and the ordering rule above
  applies to its uses; anything else is left alone and the dimension gets
  the next free `d<n>`. The .f3d, .ipt and FreeCAD imports give a driven
  dimension the source file's parameter of it this way (a named FreeCAD
  reference constraint's, where the dimension measures the constraint's
  value), and add the sketch without these references when the model
  refuses one.

- **An angle of more than one turn where one turn is the most**
  warns: a move's or move face's rotation
  (`transform.angle`), a revolve's angles, a draft's, a chamfer's angle,
  an extrusion's tapers, a hole's taper, countersink and tip angles and a
  construction plane's angle. A JSON number there is radians, so
  `"angle": 90` meant as degrees turns by 5156.6°; the feature succeeds
  with the warning `Move1 angle: 90 is read as radians (5156.6°); write
  "90 deg" for degrees` (in its `warnings`, the timeline's `error`, and
  the `add_feature` or `edit_feature` result's `warnings`), or a failed
  feature's error ends with it. A value that is not a short number in
  radians (`"720 deg"`) says `Revolve1 angle: 720° is more than one turn`.
  Only a number as typed warns, with or without a sign and a unit (`90`,
  `-7`, `"450 deg"`): an angle computed from parameters or
  functions (`"d1"`, `"d660 + step"`, `"d1 + 30 deg"`), such as
  construction planes stepping round an axis, may pass a turn without a
  warning. Helices, coils, a sweep's twist and other slots that take several turns
  never warn (`parameters::one_turn_slot`, `recompute::turn_warnings`).

## Feature definitions

The `def` of `add_feature`, `edit_feature` and `preview`, and the `def`
the `feature` query returns. Design files store the same fields with
parameter names. Each type is a module `core/model/src/features/<type>.rs`.
Lengths in millimetres, angles in radians; every length, angle, quantity,
fraction and factor is a value ([Values](#values)).

Shared rules:

- What a feature's panel points out while it is open, but the user
  accepts with the result, is a remark: a fillet's or a
  chamfer's tangent chain that stops where other sharp edges meet, the
  edges that continue it left sharp ([fillet](dress-ups.md#fillet), `tangent_chain`).
  A remark is no warning and does not count in the feature's `level` or
  `status`: once the feature is accepted nothing in the application marks
  it. Agents keep the fact: each remark is an `info` notice with its
  places, after the feature's other notices, in the `timeline` and
  `feature` queries, a preview's `notices` (without `target`) and the
  results of `add_feature` and `edit_feature`, and its message is listed
  in their `remarks` (the plain words). `design_review` does not count
  it. The command panel shows a preview's `remarks` in its message line
  as information, after its infos; the pointer over the message paints
  their places. Evaluators call `EvalContext::remark` (`warn_notes`
  takes the geometry's); `Kernel::remarks` gives the geometry's with their
  places (`geometry::Shape::remarks`, kept with the feature's result in
  the result store, not in a stored shape).

## Commands

A command that brings a warning to a feature that was there before it
says so in its result: `"warnings"` lists each warning such
a feature has now and did not have before the command, as
`"<feature's name>: <warning>"` in timeline order, the text the `feature`
query gives (with the names, for agents), and `"warning_messages"` says
the same in plain words. So `set_parameter`, `suppress_feature`,
`set_marker`, `undo` and the others tell, for example, that a driven
dimension split an extruded profile and the extrude kept its region as
the pieces (`"Extrude1: region r{…} found as r{…} + r{…} after a change in
Sketch1"`), without a look at the timeline; a warning that stays as it
was is not repeated, and one that goes brings nothing. In `add_feature`
and `edit_feature` they come after the feature's own warnings (which are
without its name; no `"warning_messages"` there); in a sketch command
after its own, in both lists. A feature the command added is left out
(`add_feature` gives its own, an import reports its items). A command
whose `"warnings"` say something else (an export's, a count) keeps them
as they are. In every case each is also a warning among the result's
`"notices"`, with the feature's uid as its `target` and its places.
Tests: `core.model.sketch-refs` (`profile_selection_tests.rs`), `cli.mcp`
(`mcp-test.py`, with `"timeline": "none"`).

### Commands > Timeline and parameters

- After a command, new bodies get display names (`Body1`, `Body2`, … the
  next free number), which are saved. After an `add_feature` or
  `edit_feature` (sent itself, not run by another command), a new body
  that would get a `Body<n>` and is the only body of its component takes
  the component's name instead (New Component named Bracket,
  then an Extrude in it, makes the body Bracket), unless the component
  is the root, still has a default `Component<n>` name, is named by a
  formula, is linked (or in a linked design) or a library part, the body
  is a `base` or `derived_part` body, or another body has the name.
  Opening a design, Recompute All, Update Link, imports, links and the
  copy commands (Paste New, Make Unique) name new bodies `Body<n>` as
  before; the name comes and goes with the command's undo step. A second
  body in the component takes the next free `Body<n>`. A solid weld's bead
  is named `WeldBody<n>` instead, numbered with the other bodies (`Body1`,
  `Body2`, `WeldBody3`, `Body4`), and never takes the component's name.

#### Commands > Timeline and parameters > Feature names are not unique

Features may share a name: a sketch and the extrude made from it can both
be named `Holder` (`add_feature`, `sketch.create` and `rename_feature`
take a name in use; an empty name is refused). Default names
(`Extrude3`) skip the names in use. The model's own references,
the timeline and the application go by uid; other names are unique
(bodies, components, parameters, annotations, drawings).

## Adding a feature mid-timeline

`add_feature` with `"after": "F12"` (a feature's uid) or `"index": 3`
(the number of features before the new one) inserts the feature there
instead of at the marker:

```json
{"cmd": "add_feature", "after": "F1", "def": {"type": "extrude",
 "profiles": [{"sketch": "F1", "region": "r{c1}"}],
 "extent": {"type": "distance", "distance": 5}, "operation": "new_body"}}
```

- One undo step (`Add Extrude2`) and one recompute: the features before
  the place come from the cache, the new one and those after it are
  evaluated.

- The marker stays after the feature it was after (it counts one more);
  features after it stay rolled back. The place must be at or before the
  marker: `index` past it, `after` a rolled-back feature are refused.

- The new feature may refer only to features before it, as
  `reorder_feature` requires; a refused insert (that, an unknown `after`,
  both `after` and `index`) leaves the document as it was. A feature that
  is added but fails is in the result's `failed_features` with `edited`.

- Not with a Face's inline rules (`sheet_face` with a `rules`
  definition); the preview takes neither field.

## Preview

`preview` takes an `add_feature` or `edit_feature` command and evaluates
it on a copy of the document without committing it. An `add_feature`'s
`component` evaluates it in that component, as
`add_feature` would add it there; the active one when left out. The
result:

```json
{"uid": "F5", "name": "Extrude3", "status": "ok", "error": null, "warnings": [],
 "bodies": [{"uid": "F2.b0", "name": "Body1", "changed": true}], "removed": [], "tool": true}
```

- `bodies`: all bodies at the marker after the command (`changed`: new or
  modified by it; a changed body with faces that keep the look of the body
  they came from also has `face_appearances`, as the `bodies` query's, on
  the previewed shape: [Faces keeping tool
  appearances](solid-features.md#faces-keeping-tool-appearances));
  `removed`: the bodies it removes; `warnings`: what a
  feature that succeeded built with caveats (the `status` stays `ok`).

- A pattern adds `elements`: every element's transform as 3 rows of 4 by
  element number, suppressed ones too, and `element_points`: where each
  element is, by the same numbers ([Where a pattern's elements
  are](solid-features.md#where-a-patterns-elements-are)). A construction feature adds its
  `datum`. A sweep adds `sweep_path`, where its profile lies on its path
  ([sweep](sweeps-surfaces.md#sweep)); a pipe too, with the number of its
  path's sharp corners ([pipe](sweeps-surfaces.md#pipe)).

- A `move`, `move_occurrence` or `move_face` adds `motion`, what its
  motion was worked out from ([What a move's preview
  reports](solid-features.md#what-a-moves-preview-reports)).

- A command that places occurrences elsewhere (a joint, a
  `move_occurrence`) adds `placements`: each occurrence whose
  placement in the design changes, `path` (uids from the root, `O1/O4`;
  an occurrence inside a moved one is listed too) and `transform` (4x4,
  in the design), so a preview can show the bodies where it puts them.

- `instances` (when there are any): the occurrence/body pairs the command
  makes, each `body`, `occurrence` (uids from the root, `O1/O4`; empty in
  the root), `transform` (4x4, in the design) and `visible` (false in a
  hidden occurrence or for a hidden body); a new body has one in each
  occurrence of its component, at that occurrence's placement.
  `removed_instances`: the pairs the command takes away (`body`,
  `occurrence`). Every other body keeps its pairs: a display shows it
  where and when the `instances` query shows it, with
  `preview_body_shape` for a changed one. A body neither shown nor in a
  visible new pair (a hidden body, one in a hidden occurrence, one an
  isolation leaves out) stays hidden, also when the command changes it,
  and no body is drawn without a pair's placement (the app:
  `app/framework/PreviewBodies.hpp`).

- `preview_body_shape(uid)` returns a body as the command leaves it and
  `preview_tool_shape()` the extrusion before its boolean (a split's or
  trim's extended tool: [The extended tool of a split or
  trim](solid-features.md#the-extended-tool-of-a-split-or-trim)).

- `tool_instances` (with `tool`): where that tool is in the design. The
  tool is in its feature's component's coordinates, so there is one entry
  per occurrence of that component (one with an empty `occurrence` in the
  root): `occurrence` (uids from the root), `transform` (4x4, in the
  design) and `visible` (false in a hidden occurrence). A display draws
  the tool, and the app's provisional drag proxy of it, at these
  placements.

- An `edit_feature` preview computes the feature in its own component
  (not the active one) under its own uid, and when the marker is before
  the feature (an editor rolls it back) the feature is computed all the same, the
  later ones staying rolled back. With `through` (the marker
  the editor rolled back from) the features right after it
  that only place occurrences (joints, as-built joints, rigid groups,
  constraint sets, motion links, `move_occurrence` and `capture_position`;
  suppressed ones passed over) are computed too, up to `through`: an
  assembly's later joints and rigid groups hold in the preview as in the
  design, and `placements` lists the occurrences they place. The first
  other feature and those after it stay rolled back, so an edit's preview
  never recomputes later geometry.

- The next command or `clear_preview` drops the preview; committing the
  same command reuses its results.

### Preview > Several features in one preview

A `preview` of `add_feature` takes `more` (the
application's Fillet and Chamfer on the edges of several bodies, a
feature for each body): further definitions added after `def` in the same
copy of the document, each as its own `add_feature` would add it (into
`component` when given, the active component otherwise), and computed
together, so that the report's `bodies` mark every body the batch changes
and `preview_body_shape` gives each of them. Nothing is committed; OK adds
them as `add_feature` commands of their own, merged into one undo step
(`merge_undo`).

```json
{"cmd": "add_feature", "def": {"type": "fillet", "body": "F1.b0", "edges": ["E{F1:side1|F1:top}"], "radius": 2},
 "more": [{"type": "fillet", "body": "F2.b0", "edges": ["E{F2:side1|F2:top}"], "radius": 2}]}
```

### Scripts > A preview's answer from mitcad-cli run

`mitcad-cli run <script> --preview <command.json> <answer.json>` evaluates
the `add_feature` or `edit_feature` command in `<command.json>` after the
script as a command panel previews it ([preview](#preview)), nothing
committed, and writes the preview's answer to `<answer.json>`: its
`status`, `bodies`, a pattern's `elements` and `element_points` and the
rest. The preview is cleared before `--save` and the report, which stay
as they are. A test reads there what a panel shows from the preview, such
as where a pattern's dots are ([Where a pattern's elements
are](solid-features.md#where-a-patterns-elements-are)), with the real kernel.

## References within a command array

A plate w × h (60 × 40) with its bottom left corner at the origin, a top
side that sags 10 mm inwards (a clockwise arc of radius 50), fully
constrained, extruded by t, in one array; changing w or h afterwards
moves the corners they drive ([Point coordinates as
expressions](#point-coordinates-as-expressions)):

```json
[{"cmd": "add_parameter", "name": "w", "value": 60},
 {"cmd": "add_parameter", "name": "h", "value": 40},
 {"cmd": "add_parameter", "name": "t", "value": 5},
 {"cmd": "sketch.create", "as": "sk"},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l1",
  "start": ["0", "0"], "end": ["w", 0]},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l2",
  "start": {"ref": "l1.end"}, "end": ["w", "h"]},
 {"cmd": "sketch.arc", "sketch": {"ref": "sk.uid"}, "as": "a1", "mode": "three_point",
  "start": {"ref": "l2.end"}, "through": [30, 30], "end": [0, "h"]},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l3",
  "start": {"ref": "a1.end"}, "end": {"ref": "l1.start"}},
 {"cmd": "sketch.add_constraint", "sketch": {"ref": "sk.uid"},
  "constraint": {"type": "horizontal", "line": {"ref": "l1.made.0"}}},
 {"cmd": "sketch.add_constraint", "sketch": {"ref": "sk.uid"},
  "constraint": {"type": "vertical", "line": {"ref": "l3.made.0"}}},
 {"cmd": "sketch.add_dimension", "sketch": {"ref": "sk.uid"},
  "dimension": {"type": "radius", "curve": {"ref": "a1.made.0"}}},
 {"cmd": "add_feature", "as": "body",
  "def": {"type": "extrude", "profiles": [{"sketch": {"ref": "sk.uid"}, "point": [30, 10]}],
          "extent": {"type": "distance", "distance": "t"}, "operation": "new_body"}}]
```

The arc's `end` is written before `l3` exists, so `l3` starts at
`{"ref": "a1.end"}`, the point at (0, h), although the arc is stored from
there to (w, h); `l3` closes the outline on `{"ref": "l1.start"}`. The
dimension's result has `"status": {"dof": 0, …}`.

## Design policy

**A new component beside a part**. A new component that would
go under an owner whose policy has `components` false, from
`create_component` (New Component, also the browser's on a part) or from a
feature's new-component operation (`add_feature`, and `edit_feature` when
the edit makes the component), is placed instead in the nearest owner
above it that takes components: along the owner's first occurrence path
from the root, its parent, then that one's parent, up to the root. The
new occurrence's transform composes the owner's placement in that owner
(at the marker) with the one asked for, so nothing moves; a feature
itself stays in its own component, with the same geometry, and only its
component's parent changes. The reply names where it went: `placed_in`
(that owner), `instead_of` (the refusing owner) and `placement_warning`,
the text the application shows as a hint (`Bracket does not take
components (its policy): New Component made in Assembly instead`, or
`…: Extrude3's new component made in …`). It is one undo step, and the
active component follows the usual rule (the new component when
`create_component` activates it). When no owner above takes components,
the command is refused, with that reason. Commands run without
policy checks (importers) place it where asked. Under the general
defaults every owner takes components, so this happens only below an
owner set to `part` or with `components` turned off.

## A base feature's brief definition

The `feature` query with `"brief": true` answers a
[base feature](solid-features.md#base) with a `def` without the geometry
of its bodies: each body's `brep` has its `format`, `compression` and
`size` (of the uncompressed data, in bytes) and no `data`, and a body's
control `cage` is left out. Everything else is as in the full definition:
`source`, `operation` and the other fields, and each body's `name`,
`color`, `mesh`, `number`, `first_face`, materials and appearances. The
rest of the answer is the same. An imported body's stored geometry can be
many megabytes of text, which a reader that needs only names and sizes,
such as the application's selection card and timeline tooltip, then does
not get. A brief definition is for reading only: `add_feature` and
`edit_feature` refuse a `brep` without its data. Ask without `brief` for
the geometry, or to learn whether a body has a `cage`.

## The material a preview removes

An `add_feature` or `edit_feature` command given to [`preview`](#preview)
with `"removed_material": true` also has the model work out what the
feature removes from each body it changes: the body before the feature
minus what the feature left of it. The report gets

## The name a feature takes by default

`add_feature` without a `name` gives the feature its default name: the word
of its type and a number (`Extrude3`), or by its type with `name_by_kind`
([Joints named after their
type](assemblies.md#joints-named-after-their-type)). Sheet
rules copied from a library are named after the library's rules
(`Shop 1.5`, or `Shop 1.5 (2)` when the design has that name;
[The Sheet Rules Library](sheet-metal.md#the-sheet-rules-library)). The
query `default_feature_name` says which name that is before the feature is
added; the application shows it in the name field of a command's panel.

- `def`: the definition, or as much of it as is known: its `type`, a
  joint's `kind`, a motion link's `coupling` with its `type`, sheet rules'
  `library_rules` (`library`, `id` and the `project`, as `add_feature` takes
  them). A type the model does not know is refused, and so are library rules
  that are not there. With `library_rules` the query is of the file IO class,
  else of the model's.

### Sketch-wide behaviour > The work steps of a sketch

- **Without steps.** A design saved without recorded steps, an import
  (`.f3d`, FreeCAD, `.ipt`, …), and a sketch added whole with
  `add_feature`, have none; an `.svg` or `.dxf` inserted with
  `sketch.import_svg` or `sketch.import_dxf` is one step. The `sketch`
  query lists each point, curve, constraint and dimension no step holds
  as a step of its own, without `id` and `kind` (a text no step holds is
  not listed). Nothing is migrated: such a sketch's later edits record
  their own steps beside its items.

## Sketch commands

Ids are given out by two counters per sketch: points,
curves and texts share one numbering (`p3`, `c4` and `t5` are three
different entities, and `"p4"` names nothing when 4 is the curve `c4`),
constraints, dimensions, patterns and offsets another (`k6`). Take the ids
from a command's result (`entities`, `made`, `constraints`, `dimensions`,
in the order they were made) or from the `sketch` query; never predict
the ids a command will make. In one `model_command` array, a later entry
takes an earlier entry's ids from its result by name, `{"ref":
"l1.end"}` ([References within a command
array](core.md#references-within-a-command-array)). A
point id that names a curve is refused saying so. A sketch
definition (`add_feature`, `edit_feature`, a file) in which two of them
have the same number is refused naming both, `entity c1 has the id number
of p1: curves, points and texts share one numbering`; the first one keeps
the number.

### Airfoils in a sketch > An airfoil from a file

- **What the file says** is in the `file` of the sketch commands' results and
  of `airfoil_profile`: `name`, `points` (how many), `deviation` (the largest
  distance of a point from its curve, a share of the chord), `layout`
  (`selig` or `lednicer`) and `warnings` (lines skipped, further columns
  ignored). `add_feature` and `edit_feature` with a wing do not answer it: ask
  `airfoil_profile` first and send its `profile`.

### Geometry of other components > Sketch profiles of another component

`source` is the occurrence path the region was picked at (one of the
sketch's component), `target` the one the feature's component is seen at;
an empty path (the root) is left out, as in other links. The sketch is
evaluated in its own component and its frame moved into the feature's
coordinates by `T = placement(target)⁻¹ · placement(source)` at the
feature's point of the timeline, so the feature follows the sketch's edits
and both occurrences' placements. The feature and its bodies stay in the
feature's component (the active one for `add_feature`), the sketch in its
own. Without `link` a profile is its own component's, and a sketch of
another component is refused (`Sketch1 is in Support; a feature of Avant
cannot use it`); only a Sweep's or a Loft's region beside a path linked to
the same sketch gets the path's link ([Paths on another
component](linked-designs.md#paths-on-another-component)). The
`feature` query and the design file keep the link as given.

### Feature definitions > spatial_sketch

The definition (`add_feature`, `edit_feature`, the design file) is written
flat, ids with each item; the stored positions, normals and radii are where
the last solve left them and where the next one starts:

```json
{"type": "spatial_sketch", "support": "xy",
 "points": [{"id": "p1", "at": [0, 0, 0]}, {"id": "p2", "at": [40, 0, 0]}],
 "curves": [{"id": "c3", "type": "line", "start": "p1", "end": "p2"}],
 "constraints": [{"id": "k1", "type": "attach", "point": "p1", "source": "origin"},
                 {"id": "k2", "type": "align", "line": "c3", "axis": "x", "sense": "positive"}],
 "dimensions": [{"id": "k3", "type": "length", "line": "c3", "value": "d1"}]}
```

#### Feature definitions > spatial_sketch > Curves of a 3D sketch that grow walls and surfaces

What grows from curves in their sketch's plane takes a 3D sketch's curves
in its sketch plane, in the planar form, as its profiles are taken: a
rib's or web's `curves`, thin walls along curves (`thin.curves` of an
extrusion), and the `curves` a surface extrusion, revolution or sweep
sweeps:

```json
{"cmd": "add_feature", "def": {"type": "rib",
  "curves": {"sketch": "F1", "curves": ["c3", "c5"]}, "thickness": 2,
  "extent": {"type": "depth", "depth": 10}}}
```

The curves are those of the sketch plane's planar form (`|z|` at most 1e-6
mm), with the ids the 3D sketch has; the feature grows in and along the
sketch plane as from a 2D sketch on the same plane (the rib's thickness
across it, a web's and a surface extrusion's along its normal), and follows
the 3D sketch's edits. Chain selection (`"chain": true`) adds the curves
joined end to end to the picked ones in the sketch plane (construction
curves left out), as in a 2D sketch. The `sketch3d` query's `plane_curves`
lists the curves that lie in the sketch plane now.

### Feature definitions > equation_curve

- **Refused at once** (`add_feature`, `edit_feature`): a formula or a range
  end that is empty (`the curve needs the formula z`, `the curve needs the
  end of its range`) or does not read (`the formula y does not read: …`),
  a tolerance out of range, a `frame` that is not a plane.

#### Feature definitions > curve_on_face > Curve on Face's held ends

**In the preview.** A preview (`add_feature` or `edit_feature`) of a
`curve_on_face` with a held end reports where its curve starts or ends
there, at what holds it, under `curve_on_face`, in the feature's
component's coordinates (as the preview's `curve`):

```json
{"curve_on_face": {"start": [12.0, 8.0, 20.0]}}
```

#### Feature definitions > construction_plane, construction_axis, construction_point > Path limits in the preview

The preview of a `construction_plane` of type `along_path` and of a
`construction_point` of type `along_path` (`add_feature` and
`edit_feature`) reports, beside its `datum`, where its path begins and
ends and where the datum stands on it, for the panel's markers at
Distance 0 and 1 and its Distance handle (an arrow for a point) that drags
the datum along the path:

```json
"datum": {"type": "point", "point": [25, 0, 0]},
"path_limits": {"start": [0, 0, 0], "end": [60, 40, 0], "length": 100, "closed": false,
                "at": 25, "tangent": [1, 0, 0]}
```

- `start`, `end`: the path's points at the fractions 0 and 1 (with
  `physical`, at the lengths 0 and `length`), through the same path
  evaluation as the datum (`EvalContext::path_point`): the chain's order,
  `reversed` (its stored direction), the occurrences the path is linked
  from; in the datum's coordinates, as `datum.origin` is.

- `length`: the path's length in mm, as its fractions measure it
  (`resolve_path_length`, `core/model/src/features/geom_ref.rs`): the sum of
  a sketch chain's pieces, a 3D sketch's route or an Intersection Curve
  measured along it; for a path of body edges how far the fraction 2 lies
  past the fraction 1 along the end tangent, as the kernel's chain goes on
  straight past its end.

- `closed`: the two points one, within the join tolerance of where they
  lie (`join_tolerance_of`): a closed sketch chain, a circle, a closed
  route.

- `at`: how far along the path the datum stands, in mm from its start:
  the `distance` times `length`, or with `physical` the `distance` itself.
  The value the preview was made with, so that the handle starts from the
  place the preview shows (not from a value typed since).

- `tangent`: the path's unit tangent there, the way the distance grows,
  in the datum's coordinates (for a plane its normal before `flip`; with
  `flip` the `datum`'s normal points against it).

#### Feature definitions > construction_plane, construction_axis, construction_point > Display size and Keep Screen Size

- `add_feature` and `edit_feature` take `display_offset` and `screen_size`
  as they take `display_size` below, in the same undo step: for a new
  feature left out is none and off, an edit keeps what is left out, and a
  null `display_offset` clears it. `screen_size` true on another feature
  type is refused (`only construction planes and axes keep a screen size`).

- `add_feature` takes `display_size` (mm; a `construction_plane` or
  `construction_axis` only, greater than 0 and at most 1 000 000; left
  out or null: none): the feature and its display size in one undo step
  (the add's label). `edit_feature` takes it too (mm, as above; null
  clears it; left out keeps it as it is): the edit and the size in one
  undo step (the edit's label; `Resize Plane1` when the definition stays
  as it was).

- A preview (`preview` of `add_feature` or `edit_feature`) takes the same
  `display_size`: its `datum` `drawn` is at that size (`source`
  `display_size`); null draws it fitted, left out an edited feature's own
  size (`Document::preview_drawn`). `display_offset` likewise;
  `screen_size` is taken and changes nothing in `drawn`.

### Feature definitions > measured_parameter

```json
{"cmd": "add_feature", "def": {"type": "measured_parameter",
  "parameter": "total_length1 = 389.149 mm", "value": "total_length",
  "picks": [{"geometry": {"body": "F2.b0", "edge": "E{F2:end(r{…})|F2:side(c1[c4,c2])}"}},
            {"geometry": {"body": "F4.b0", "edge": "E{…}"}, "occurrence": "O1"}]}}
```

#### Feature definitions > measured_parameter > A wing's values

```json
{"cmd": "add_feature", "def": {"type": "measured_parameter",
  "parameter": "wingspan1 = 0", "value": "wingspan", "wing": "F1"}}
{"cmd": "add_feature", "def": {"type": "measured_parameter",
  "parameter": "structure_mass1 = 0", "value": "structure_mass", "wing": "F2"}}
```

## Planes from another component's origin

A construction plane's definition names origin datums (`"xy"`, `"y"`) of
its own component. `"origin_links"` names those of another component
instead: an `OccurrenceLink` per origin datum, keyed by its id, as
`datum_links` is keyed by a datum feature
([Geometry of other components](#geometry-of-other-components)). An origin
datum listed there is the linked component's (the root's, with no
`source`), moved into the plane's coordinates by the placements at the
plane's point of the timeline; one not listed stays the plane's own
component's. A plane at an angle about the root's Y axis from the root's
XY plane, made in a component placed through occurrence O1:

```json
{"cmd": "add_feature", "def": {"type": "construction_plane",
 "definition": {"type": "angle", "line": "y", "angle": "45 deg", "plane": "xy"},
 "origin_links": {"xy": {"target": "O1"}, "y": {"target": "O1"}}}}
```

A link of an origin datum the definition does not use is refused ("the
link of the origin XZ names nothing the plane uses"), and so is an id
that is no origin datum. The links follow reparenting and copies as
`datum_links` do, go to the replacement's component or are marked in
Replace Component ([Replace
Component](linked-designs.md#replace-component)), count as references for
the design policy, and make
the plane `fixed` where it is when its component is saved on its own
with the linked component outside. The `.f3d` import writes them for a
plane at an angle picked in the assembly about another component's
origin axis (the decoder's `_f3d_origin_component` of the axis, the
component whose origin it is), where the plane's own origin planes do
not give the file's stored plane: the first reading in the stored
plane's place is kept, the own origin planes before that component's,
so a plane that lies there without links takes none.

## Silhouette Curve from a draft analysis

- **`definition`** is a feature of `component`, the bodies' own: activate it
  before `add_feature`. It has no `angle`, so it is the silhouette; an
  `angle` in it is measured along the pull, as the analysis measures it.

#### Feature definitions > extrude > Extrude's start and extents

`extent`, each side with an optional `"taper"` (radians; positive widens
the profile away from the start: the outside grows and holes shrink;
[Extrude's tapers](#extrudes-tapers)):

- `{"type": "two_sides", "side1": <side>, "side2": <side>, "signed":
  true}`: side one along the direction, side two against it, each
  `{"type": "distance", "distance": d}`, `{"type": "to_object", "object":
  …, "offset": o}`, `{"type": "through_all"}` or `{"type": "to_next"}`
  with its own `"taper"`. A side of distance 0 leaves one side.
  Two sides `through_all` go past every participant body both ways; where
  none lies one way (a sketch on the foot of the body it cuts), that side
  is as long as the other. Beside another kind of side, a `through_all`
  side with no body ahead fails the feature (`there are no bodies in the
  extrude direction`).
  - With `"signed": true` (what the Extrude and Surface Extrude panels
    send) the distances are signed. Side one ends `d1` along the direction
    and side two `d2` against it, so a negative distance ends on the other
    side's side and the solid lies between the two ends only: 50 and -30
    make a solid from 30 to 50 along the direction that does not touch the
    start, -30 and 50 the same on side two's side. The ends must not meet
    or cross (`d1 + d2 > 0` for two distances, else `the two sides
    overlap: side 1 ends at 50 and side 2 at 50 along the extrusion
    direction …`). A negative distance beside a side up to an object or
    through all cuts that side off where it ends. The side that holds the
    solid keeps its taper, measured from the start as without the other
    side's end (the solid is the part of that side's tapered solid past
    the other end); the short side's taper shapes nothing. The cap where
    the short side ends is named as that side's far cap (`start` for side
    one, `end` for side two). Join, Cut and Intersect take the solid as it
    is. A face profile's extrusion (`profile_face`) and a surface
    extrusion of curves (`surface` with `curves`) take signed distances
    alike.
  - Without `signed` (the features the imports add, and designs that
    were saved without it) the sign of a side's distance does not turn the
    side: each goes its own way by its size (a negative second distance
    beside a side through all reaches that far the other way, as the
    stored designs measure it). `add_feature`, `edit_feature` and their
    previews refuse a negative side distance there, given as a number, a
    parameter or an expression (`side 2's distance is -5: without
    "signed": true each side of a two-sided extrusion goes its own way
    …`). An edit that keeps a side's negative distance as the feature has
    it passes. Features the imports add keep their negative distances,
    which evaluation takes by their size.

#### Feature definitions > extrude > Extrude's automatic operation

The preview of an `add_feature` or `edit_feature` of an extrusion can
suggest an operation from where the tool lies: `"auto_operation": true`
(optional, false by default). A failed preview of `def` (a Join or Cut
that reaches no body) still carries the suggestion:

```json
{"cmd": "add_feature", "auto_operation": true,
 "def": {"type": "extrude", "profiles": [...], "extent": {"type": "distance", "distance": -5},
         "operation": "new_body"}}
```

An edit uses the same response field:

#### Feature definitions > Patterns > rectangular_pattern

**Two sides.** With `"layout": "two_sided"` the copies are two runs that
start at the original and share it, `direction1`'s elements and then
`direction2`'s, each with its own `quantity` (the original included) and
`distance` (a spacing, or an extent from the original to the run's last
copy), and no copy at a combination of the two:

- Refused by `add_feature` and `edit_feature`: no `direction2` (`a
  two-sided pattern needs a second direction`), a `direction3` (`a
  two-sided pattern has no third direction`), a symmetric direction (`the
  directions of a two-sided pattern cannot be symmetric`).

**To an object.** With `"distance_type": "to_object"`, along each
direction the extent is measured on every recompute from an object of
the original to an object to pattern to, so the copies follow both when
the design changes:

- Refused by `add_feature` and `edit_feature`: a direction without
  `from` (`direction 1 has no face, edge or point to measure from`),
  without `to` (`direction 1 has no object to pattern to`) or with a
  `distance` (`direction 1 patterns to an object and has no distance of
  its own`); a spacing or extent whose direction has `from`, `to`,
  `offset` or their occurrences; an object that is not a face, a plane,
  an edge or a point (an axis, a body, sketch curves).

#### Feature definitions > combine > A Combine that leaves the solid geometry unchanged

A `combine` that succeeds but leaves the solid geometry as it was says so
with a remark (information, see [Notices](core.md#notices)): in a
preview's `remarks` and its `info` notices, and in the result of the
`add_feature` or `edit_feature` that adds or edits it (`remarks`, and an
`info` notice with the combine's uid as its `target`). It is no warning:
the feature's `status` stays `ok`, its `level` null, and neither
`recompute` nor the timeline repeats it. The result and `keep_tools` are
as for any combine.

- The application shows the remarks of an `add_feature` or `edit_feature`
  result in the message area as information when the command applies
  (from a command panel when it closes, in place of "Done."), and logs
  `Feature remark: …`. This holds for every feature's remarks (a Fillet's
  short tangent chain, a Cell Grid's summary).

#### Feature definitions > combine > A Combine cut's clearance

The cut then uses temporary copies of the tools grown by the clearance on
every side (each face moved along its normal out of the material, the
faces beside it extended along their own surfaces, so the edges stay
sharp; each solid of a tool on its own), each where the tool is read (in
its occurrence, moved into the combine's coordinates first): a 10 mm pin
with a 0.15 mm clearance cuts a 10.3 mm cavity whose end lies 0.15 mm past
the pin's. The tools themselves do not change: with `keep_tools` they stay
as they are, without it they are removed. The cavity's faces keep the
names of the tool faces they come from. Left out or 0, the tools cut as
they are. Refused in words: a `clearance` on a `join` or an `intersect`
(`a clearance applies only when the operation is Cut`), a negative one
(`the clearance must not be negative`, also when a parameter change brings
it in), and a tool without a solid (`a clearance needs solid tool bodies:
a surface body cannot be grown`); a tool the kernel cannot grow fails the
combine (`a tool body cannot be grown by the clearance: …` with the
kernel's reason), the target and the tools as they were. Preview,
`add_feature`, `edit_feature` and recompute work alike. The Combine
panel's **Clearance** writes it (app/COMMANDS.md, *Combine*).

### Feature definitions > envelope

A new body that stands for bodies: a light outer skin wrapped round them
(`shape` `wrap`, the default) or the smallest box that holds them
(`shape` `box`). With `add_feature` and `edit_feature`, preview, Undo and
persistence as any feature.

## Tool bodies a join leaves apart

A `combine` join gives one body per disconnected piece of its union.
Where tool bodies end up in pieces of their own, the combine says which:
a remark as [above](#combine) (the
preview's `remarks` and `info` notices, the result of `add_feature` and
`edit_feature`; no warning, nothing on a recompute), one per kind, each
with the boxes of the pieces it is about as its places
(`{"kind": "box"}`), painted while the pointer is over the message. A
tool belongs to the piece holding most of its named faces; a piece that
holds no tool (a solid of a target that was several before) is not said.
Each piece of tools is asked whether it touches the target's piece
(`Kernel::touch_within`: Join's own contact test, which measures only
faces near each other; not how far apart they are, which is costly for a
target of thousands of faces):

| Kind | When | Remark (one tool; several: "3 tool bodies …, so they stay separate bodies …") |
|---|---|---|
| touching | within 1e-4 mm of the target's piece (or the document's join tolerance where larger) | "A tool body touches the target body only along an edge, a line or at a point, so it stays a separate body: bodies join only where they overlap or share a face. Make it overlap the target body a little to join it." |
| apart | farther | "A tool body does not touch the target body, so it stays a separate body. Move it onto the target body to join it, or leave it out of the tools." |
| not measured | a kernel that does not measure, or pieces past the 32nd | "A tool body stays a separate body: it does not overlap the target body or share a face with it." |

- A join that fused nothing and leaves no tool touching says "The bodies
  do not touch …" as before; one that fused nothing but leaves tools
  touching says the touching remark (and the apart one for the others).

- Bodies that are not tools are neither counted nor painted: a body left
  out of the selection is told from a tool that stayed apart.

- Nothing changes in the result: no gap is bridged and no tolerance
  grown; the union fuses what it fuses (bodies within the join tolerance
  that share a face), and each piece is a body as before. A join kept one
  body (`one_body`, an import's) and a sheet metal join say nothing of
  it.

- A piece that holds one tool alone is that tool as it was, and the
  target's piece is the union of the target with the tools that fused
  only: a tool touching the target along a line where their faces are
  tangent leaves neither body open there (where the union of them all
  split the narrow band they share between the two). A piece of several
  tools stays as the union made it; where the target's union made again
  comes out in a different number of pieces, the first union's pieces
  stand. Where no piece of tools touches the target's, the first union
  split nothing between them: the target's piece is that union's, and the
  union is made once.

## New Bodies and New Components

**Answers.** `add_feature`, `edit_feature` and `preview` list the areas in
`areas`, one row each: `area` (its number), `profiles` (`sketch`,
`region`), `curves` (`sketch`, `curve`) or `edges` (`body`, `edge`),
`bodies` (uids; none for an area the sketch has no more), and with
`new_components` `component` and `occurrence`. The `timeline` query lists
the components in `made_components`.

### Fan: axial, ducted and blower > A definition to begin with

The answer: `definition`, ready for `add_feature` with a `plane`, `full`, the
same with every part the kind may have, `values`, the values of that by their
slots, `options`, the parts in the definition, `size`, `hub`, and `dropped`: the
kept values that no fan of this size has together with the others, by their
slots, each with what is wrong with it. They have the size's values instead.
Nothing in the design changes.

#### Feature definitions > loft > Tangent edges

`tangent_edges`: what the loft does with a section's edges that meet
tangentially (within the model's angular tolerance, 1e-6 rad):

- `merge` joins each run of them into one smooth edge before the loft, so
  that the side between such runs is one face. A new loft from the panel or
  MCP takes `merge` (MCP fills it in where an `add_feature` of a loft
  leaves it out; an `edit_feature` keeps what its definition says).

### Feature definitions > patch

Fills sketch regions or a closed loop of a body's edges with new surface
bodies. Patch, [stitch](#stitch) and [thicken](#thicken) are the three
features of surface (sheet) bodies beside the [surface
modelling](#surface-modelling) families, with `add_feature` and
`edit_feature`, ordinary parameters, preview, Undo and persistence. Their
inputs are any surface bodies: patches, a loft's `surface`, a `delete_face`
that leaves the gap open, imported surfaces; mesh bodies are refused ([Mesh
bodies in surface
operations](import-export.md#mesh-bodies-in-surface-operations)). None of the
three changes the bodies it reads, but those a stitch sews or a thicken
joins, cuts or intersects. The definitions are `features/patch.rs`,
`stitch.rs` and `thicken.rs`, the kernel's inputs `crate::surfaces`, the
OCCT side `geometry/src/surfaces.cpp`.

#### Feature definitions > thicken > Hiding the thickened surface bodies

A command that makes a `thicken` start to thicken a surface body
(`add_feature` of a Thicken, or an `edit_feature` that gives one a body of
`bodies` it did not thicken before) hides that body in the same undo step,
so that the view shows the solid made of it, as a sketch hides when a
feature first uses it: the body's `visible` becomes false (the `bodies`
query lists it with `"visible": false`). The body stays in the design with
its faces and their names; Undo shows it again, and `set_body_visible`
shows it.

### Feature definitions > boundary_fill

Solids made of the cells that tool bodies (and planes) enclose
(`features/boundary_fill.rs`, `Kernel::boundary_cells`,
`geometry/src/boundary_fill.cpp`), with `add_feature` and
`edit_feature`, preview, Undo and persistence; the application's Boundary
Fill command makes and edits it
([app/COMMANDS.md](../../../../app/COMMANDS.md), "Boundary Fill").

### Feature definitions > form

A Form is a body whose surface is the Catmull-Clark limit surface of an
editable control cage, made an exact B-rep: a solid when the cage is
closed, a surface body when it is open. The cage is the feature's stored
data (`add_feature`, `edit_feature`, the design file); the `form.*`
commands edit it, each one undo step, and the features after the Form
recompute. Fillets, holes, booleans and exports work on the result as on
any body. The model side is `core/subdiv` (the cage, its edits, the
subdivision and the patches, no OCCT), `core/model/src/features/form.rs`
(the feature) and `core/model-commands/src/document/forms.rs` (one edit, one
step); `docs/architecture.md`, "Forms", says how the limit surface
becomes faces.

## Surface modelling

Features that make and change surface (sheet) bodies, beside
[patch](#patch), [stitch](#stitch) and [thicken](#thicken), with
`add_feature` and `edit_feature`, ordinary parameters, preview, Undo and
persistence. Their inputs are any surface bodies (and the faces of solids
where a family says so); mesh bodies are refused ([Mesh bodies in surface
operations](import-export.md#mesh-bodies-in-surface-operations)). The
kernel's methods are grouped under "Surface modelling" in `Kernel`
(`core/model-base/src/kernel.rs`), the OCCT side is
`geometry/src/surface_*.cpp`. The application has them in the SURFACE tab
([app/COMMANDS.md](../../../../app/COMMANDS.md), "Surface modeling").

#### Surface modelling > Surface extrusions, revolutions, sweeps and lofts > Curves out of a 3D sketch's plane

```json
{"cmd": "add_feature", "def": {"type": "extrude", "surface": true,
  "curves": {"sketch": "F1", "curves": ["c7"]}, "direction": [0, 0, 1],
  "extent": {"type": "distance", "distance": 3}, "operation": "new_body"}}
```

The distances run along the direction (`flip` and a second side as for
other surface extrusions of curves; a taper leans the walls across the
direction, [Tapers of curves' walls](#tapers-of-curves-walls); no end at an
object). When one or more of the listed curves leave the sketch plane, all of them are
taken in space, and `"chain": true` adds the curves joined to them at the
3D sketch's joints (construction curves left out). Curves all in the
sketch plane are taken in the planar form ([Curves of 3D sketches that
grow walls and surfaces](sketch-3d.md)). Without a `direction` a curve out
of the sketch plane fails the feature, naming the sketch (`3DSketch1's c7
does not lie in its sketch plane: …`), as do the other features that grow
from curves in their sketch's plane.

#### Surface modelling > Surface extrusions, revolutions, sweeps and lofts > A 3D sketch's reference curves

```json
{"cmd": "add_feature", "def": {"type": "helix_curve",
  "axis": {"origin": [5, 0, 0], "direction": [0, 0, 1]},
  "radius": 10, "pitch": 5, "revolutions": 4}}
{"cmd": "add_feature", "def": {"type": "spatial_sketch", "support": "xy",
  "points": [], "curves": [{"id": "c1", "type": "reference",
  "source": {"feature": "F1"}}], "constraints": []}}
{"cmd": "add_feature", "def": {"type": "extrude", "surface": true,
  "curves": {"sketch": "F2", "curves": ["c1"]}, "direction": [0, 0, 1],
  "extent": {"type": "distance", "distance": 2}, "operation": "new_body"}}
```

A helix stays a helix: the wall is the prism of the exact helix (its curve
built on its cylinder as every helix path is). Without a `direction` a
reference curve is refused, as it is in every path: it is no path piece
(draw a curve on it).

#### Surface modelling > Surface extrusions, revolutions, sweeps and lofts > Tapers of curves' walls

```json
{"cmd": "add_feature", "def": {"type": "extrude", "surface": true,
  "curves": {"sketch": "F1", "curves": ["c1"]},
  "extent": {"type": "distance", "distance": 20, "taper": "3 deg"},
  "operation": "new_body"}}
```

## Thicken hides its surfaces

A command that makes a `thicken` start to thicken a surface body (`add_feature` of a
Thicken, or an `edit_feature` that gives one a body of `bodies` it did not
thicken before) hides that body in the same undo step, so that the view
shows the solid made of it, as a
sketch hides when a feature first uses it: the body's `visible` becomes
false (the `bodies` query lists it with `"visible": false`). The body
stays in the design with its faces and their names; Undo shows it again,
and `set_body_visible` shows it. Which Thicken thickens which body is
compared before and after the command, so an edit that keeps them (another
thickness, the operation), a recompute and a reopen leave a body shown by
hand shown; another Thicken of the body hides it again. A body that is
hidden already, or whose visibility follows a condition (`visible_when`),
keeps it. So does a body of which only some faces are thickened (`faces`);
one whose picked faces are all it has hides. The `participants`, and
the bodies a join, cut or intersection without participants works on,
keep their visibility; deleting or suppressing the Thicken later leaves
the body's visibility as it is. The `.solidcraft` import shows a
thickened surface again unless the file names it among its hidden bodies.

#### Feature definitions > fillet > Tangency weight of a tangent set

A fillet set without curvature continuity (`continuity` left out or
`tangent`) whose size is `constant` or `chord_length` takes a
`tangency_weight` (0.1 to 2, unitless, a parameter slot as for G2 sets)
too:

```json
{"cmd": "add_feature", "def": {"type": "fillet", "body": "F2.b0", "sets": [
  {"edges": ["E{…}"], "size": {"type": "constant", "radius": 2},
   "tangency_weight": 2}]}}
```

At 1 (or left out) the set is the rolling ball's circular rounding.
Otherwise its cross-section, in every plane across the edge, is the conic
from the rolling ball's contact point on one face to that on the other,
tangent to both faces: the rational quadratic whose poles are the two
contact points and the corner where the faces' tangents meet, its middle
weight the weight times sin(phi / 2), phi the angle at that corner
(sin(phi / 2) alone is the circular arc). Above 1 it bulges towards the
corner (on a right angle edge of radius r, weight 2 crosses the bisector
0.293 r from the edge's corner, the circle 0.414 r), below 1 towards the
chord. The contact lines are the circular rounding's. It is the
cross-section of the weighted tangent roundings stored in `.f3d` designs,
which the import gives this way (a design's three blends of weight 2:
each section the degree-raised conic to 1e-5).

#### Feature definitions > chamfer > The vertex form

A `chamfer` with `vertices` cuts corners off a body: each corner by the
triangle through the points at its distances along its three edges from
the vertex, the rest of those edges left straight and sharp. It is a form
of its own, next to the edge form:

- Slots: `vertices[i].distance` and `vertices[i].distances[k].distance`
  take numbers, parameter names and expressions as other slots do. A
  value that is not a finite length greater than zero is refused at
  `add_feature` and `edit_feature` (and fails the feature when a
  parameter later makes it so); a vertex listed twice, a Three Distances
  corner with other than three distances or with an edge twice, and a
  name of a feature that does not come before the chamfer are refused.

#### Feature definitions > chamfer > A bevel wider than a rounded corner on its chain

`add_feature` and `edit_feature` of a chamfer (edge sets) whose chain
runs round a rounded corner smaller than the bevel reaches are refused.
On a flat face beside a chained edge between faces meeting convexly, the
bevel's line round a convex arc of radius r (its centre on the face's
side) lies on an arc of radius r − d, d the bevel's reach along that face;
past d = r it crosses itself, and the kernel's bevel would fold over there
into spikes and thin faces. The chain is the selection with its tangent
chain where `tangent_chain` is on, the selected edges alone where it is
off (their run-on is carried on straight or runs out, never round the arc
at the bevel's width). The reach on a face is `distance` for
`equal_distance`; for `two_distances` `distance1` on the face it is
measured on (the reference face, carried along the chain as the kernel
takes it) and `distance2` on the other; for `distance_angle` `distance`
and `distance · tan(angle)`. The error, before anything is built:

#### Feature definitions > What roundings and bevels share > Setback distances per corner

A `fillet` and a `chamfer` take `setbacks`: the corners where the
feature should stop its roundings or bevels at a distance of the
user's own, instead of the distance the geometry works out. Each entry
has exactly two fields, a vertex of the body and a distance in
millimetres:

- **The panel's distances.** The preview of an `add_feature` or
  `edit_feature` of such a fillet or chamfer reports
  `"setback_corners": [{"body": "F2.b0", "vertex": "V{…}", "distance":
  4.5}, …]`: every corner the feature sets back on its body, with its
  worked-out distance. The list is the same whatever is listed, and it is
  also kept when the feature then fails, so a corner whose automatic
  setback cannot be built still shows a starting distance. Without such
  corners the key is left out. The preview of an `add_feature` with
  `more` (a fillet or chamfer on each body of the picks; several features
  in one preview, in the core reference) lists the corners of every feature of the batch, the first's first, so
  that the panel starts a row on any body at its corner's worked-out
  distance.

#### Feature definitions > What roundings and bevels share > Setbacks refused by the geometry with nothing changed

- **Refused, nothing changed.** An `add_feature` (also at a timeline
  position, or with a uid of the caller's) or an `edit_feature` of a
  `fillet` or `chamfer` whose `setbacks` list is not empty is refused when
  the feature then fails at a listed corner: the design, the timeline, the
  parameters and the undo history stay as they were. These are the
  geometry's refusals of a listed setback: too small for the roundings' or
  bevels' reach ("the setback at a corner is too small: the roundings meet
  each other farther from the vertex"), longer than an edge or a rounding
  at the corner ("…an edge is shorter than the setback", "…a rounding is
  shorter than the setback"), two setbacks that leave none of an edge
  between them ("the setbacks at the two ends of an edge leave none of it
  between them"), a vertex that is not on the body or where the feature
  sets no corner back, and a corner patch, a cut across the roundings or
  the closed solid that cannot be built. The refusal is the failure's
  text: its words for a person, its detail with the vertex and edge names
  for agents, and its places (the vertex, and the edge where one is
  involved), which the panel paints.

### Feature definitions > delete_face

- **Closed over.** Where the faces around lie on the same surfaces as the
  deleted faces (a region `split_face` cut out of a face), they close over
  them and the body keeps its shape: only the edges around the deleted faces
  go. The feature then has a remark (shown in the command panel while it is
  open, an `info` notice in the results of `add_feature` and
  `edit_feature`, nothing in the timeline's level): `The faces around lie on
  the same surfaces as the deleted faces and close over them, so the body's
  shape is unchanged: only the edges around the deleted faces are gone.`
  It is given where points inside each deleted face (every face the name
  stands for) all lie within 1e-5 mm of the healed body's faces; a kernel
  that cannot list or measure the points says nothing.

### Feature definitions > hole

- `thread` (a tapped hole): `standard` (`iso_metric` default, `unified`,
  `whitworth`, `npt`, `tyre_valve`, `forming_screw`, `trapezoidal`,
  `iso_taper`, `iso_parallel`, `custom`), `designation`, `class`, `right_handed` (default
  true), `modeled` (ISO metric, Unified, tyre valve, forming screw,
  trapezoidal, custom and NPT only), and `length`, `offset` from where the
  hole's wall starts: the hole's start, or the bottom of its counterbore,
  countersink or counterdrill (the whole wall when left out; the drill
  keeps its `extent`; [Thread depth and fade](#thread-depth-and-fade)), a
  modelled thread's `fade` and an `undercut` ([Thread undercuts from
  public tables](#thread-undercuts-from-public-tables)), and for a
  modelled thread `radial_clearance` and `flank_clearance`; a custom
  thread's `custom` size and a modelled thread's `starts` ([Custom and
  multi-start threads](#custom-and-multi-start-threads-modelled-trapezoidal-threads));
  as for the [thread](#thread) feature.
  - A modelled thread's `ends` as the thread feature's: `run_out` runs the
    grooves out into a countersink's or counterdrill's cone that opens
    away from the thread, `flat` stops them flat with a lip at the cone's
    root. An `add_feature` or `edit_feature` without it gives `run_out`,
    and the design file stores it with every modelled thread; a hole's
    modelled thread stored without `ends` in a design file is read as
    `flat`, so that the hole keeps its shape and the names at its thread's
    ends (saving writes `flat`). Ignored on a cosmetic thread.
  - The bore is the size's basic minor diameter (a custom thread's basis's,
    D − 5H/4 on the ISO metric basis; a trapezoidal thread's D1 = d − P);
    `diameter` is then ignored.
  - A taper pipe thread (`npt`, `iso_taper` `Rc …`) with `"taper": true`
    keeps `diameter`, the tap drill (the `thread_sizes` query's
    `tap_drill`, the Hole panel's default), and tapers the bore from the
    hole's start: 1:16 on the diameter from its minor diameter at the
    opening, down to where it meets the drilled bore, cosmetic or modelled
    (see [thread](#thread)); `diameter` must then be greater than zero.
    Without `taper` its bore is the size's minor diameter, nothing tapers,
    and NPT cannot be modelled.
  - Patterns and mirrors of a tapering hole (or of one with a modelled
    thread) copy the hole feature, not only its tool.

#### Feature definitions > hole > A hole's placement sketch

**`add_feature` with `placement_sketch`.** A hole's `add_feature` takes
the places of its holes, each as a hole's [`at`
placement](#the-at-placement) takes one on a face, all on the same
planar face of a body:

```json
{"cmd": "add_feature",
 "def": {"type": "hole", "diameter": 5, "extent": {"type": "through_all"},
         "placement": {"type": "face", "body": "F2.b0", "face": "F2:end(r{…})",
                       "points": [[12, 10, 20], [40, 25, 20]]}},
 "placement_sketch": [
   {"face": {"body": "F2.b0", "face": "F2:end(r{…})"},
    "edge1": {"body": "F2.b0", "edge": "E{…}"}, "offset1": 10,
    "edge2": {"body": "F2.b0", "edge": "E{…}"}, "offset2": 12},
   {"face": {"body": "F2.b0", "face": "F2:end(r{…})"},
    "edge1": {"body": "F2.b0", "edge": "E{…}"}, "offset1": "25 mm",
    "edge2": {"body": "F2.b0", "edge": "E{…}"}, "offset2": 40}]}
```

In one undo step, named as the hole's add, the model adds a sketch on
that face (`plane: {"face", "body"}`, in the command's `component`) with
a point where each place puts its hole (the `place_frame` origin), each
place's lines projected into it once, linked (a body's edge by its
name, a sketch line as it is, an origin or construction axis as a
datum), and each point's two distances as driving `point_line_distance`
dimensions to them (a number's size, an expression as it is); then the
hole with its placement replaced by `{"type": "sketch_points", "sketch":
<the sketch>, "all": true}`. The reply is `add_feature`'s with `sketch`,
the sketch's uid. All or nothing: a place that does not resolve, a
projection or dimension refused, or the hole refused leaves the design
and its undo history as they were. Refused before anything is added: an
empty list (`placement_sketch lists the places of the holes: one at
least`), a place off a face of a body (`the holes of a placement sketch
are placed on a face of a body`), places on two faces (`... are placed
on one face`), another feature than a hole (`a placement sketch is a
hole's: placement_sketch goes with a hole only`), and `uid`, `after`,
`index` or `fit_faces` with it (both are added at the marker). The
preview takes the field too and shows the definition as it is: the
application gives the holes at the clicked points as a `face` placement,
so the preview makes no sketch and Cancel leaves none.

Code: `core/model/src/features/hole.rs` (`HolePlacement::SketchPoints`'s
`all`, `placement_points`, `HoleDef::count_with`),
`core/model-api/src/hole_sketch.rs` (`add_hole_with_sketch`), the
`add_feature` command and preview in `core/model-api/src/lib.rs`. The
application's side: [app/COMMANDS.md](../../../../app/COMMANDS.md) "Several
holes by clicks on one face". Tests:
`core/model-tests/features-holes/src/hole_placement_sketch_4777_tests.rs` (a
hole on every point: lone points only, a point added and removed, a dimension
changed; `placement_sketch`: the sketch with its points, projections and
distances, one undo step, a distance changed, Undo of both).

### Feature definitions > thread

- `ends` (modelled only): `run_out` (the run-outs above) or `flat`: the
  grooves stop flat at every end that is not free (a cone or countersink
  that opens away from the thread too), and no run-out along a chamfer at
  an end inside the face. An `add_feature` or `edit_feature` of a
  modelled thread without it gives `run_out`, and the design file stores
  it with every modelled thread. A modelled thread stored without `ends`
  in a design file is read as `flat`, so that the design keeps its shape
  and what refers to its threads' ends (a chamfer or fillet on an edge of
  an end, its pieces' names) keeps working; saving writes `flat`, and an
  edit of the thread without `ends` gives it the run-outs. An import sets
  it to what the source program does: the `.f3d` import `flat` (the
  file's threads end at their faces' ends and leave a cone's lip), the
  FreeCAD and `.solidcraft` imports `run_out` (their grooves run on
  through a countersink or cone at a face's end). Ignored on a cosmetic
  thread.

- `add_feature` of a thread takes `fit_faces` (and `shared`): the thread
  added and its faces fitted to it in one undo step ([Fitting the face to
  the thread](#fitting-the-face-to-the-thread)).

#### Feature definitions > thread > Thread libraries of one's own

**Choosing a size.** A thread's `custom` (a tapped hole's
`thread.custom`) may be `{"library_size": {"library": "project", "id":
"rms-08", "project": "<project folder>"}}`, or by designation
`{"library_size": {"designation": "RMS 0.8 in - 36", "basis":
"whitworth"}}` (`basis` optional): among the choosable library sizes
(built-in sizes are chosen by `standard` and `designation`), it succeeds
only when exactly one is left, else it fails listing each candidate's
basis, place and list. The command then stores a named custom thread
(`thread.standard` `custom`) with the size's major diameter and pitch in
mm, its basis and designation, and its origin:
`"origin": {"library": "project", "id": "rms-08", "version": 1}` (and
`declined`, see below). The feature never reads the library to rebuild.
`add_feature` and `edit_feature` with `library_size` are of the file IO
class.

### Feature definitions > Fitting the face to the thread

A face whose diameter is too far from the thread's (the first warning
above) is fitted by changing what sets its diameter to the thread's crest
diameter: the minor diameter on a hole, the major diameter on a shaft.
The thread's evaluation finds what sets it
(`core/model/src/features/thread/fit.rs`) and keeps it with the result
(`thread_fits`, also in the result store); `auto_fix` and `add_feature`
with `fit_faces` change it (`core/model-commands/src/document/thread_fit.rs`).

- `add_feature` of a thread with `"fit_faces": true` (and `shared`) adds
  the thread and fits its faces in one undo step (`Add Thread1`); its
  result has `fitted` (as `auto_fix`'s) and `fit_left` (`face` and its
  `reason` or `choice`). The same in a preview (`fit_faces`, `shared`): it
  shows what moves with the face. A preview of a thread whose faces do
  not fit has `thread_fits`: each `face` (its name, for agents), `body`,
  `diameter`, `needed` (mm), `internal`, `fixable`, and `reason` (why
  not), `source` (the feature that sets it) or `choice` (`parameter`,
  `others`).

### Gears > gear

| Query | Fields | Result |
|---|---|---|
| `gear_values` | `uid` (a gear feature) or `def` (a definition as `add_feature` takes it, without `type`; [printed fit parameters](printing.md#printed-fit-parameters) named in it are evaluated at their defaults) | `kind`, `module`, `teeth`, `transverse_module`, `pressure_angle`, `circular_pitch`; `bore_diameter` (given, or a seated or placed gear's from its shaft at the timeline marker, with `shaft_diameter` and the `seat` as `seat_frame` gives it); `hub_diameter` (given or worked out) and `computed` (`["hub_diameter"]` when worked out); `pitch_diameter`, `base_diameter`, `outside_diameter`, `root_diameter`, `tooth_thickness` (at the pitch circle), `undercut`, `form_diameter` (where the involute starts), `helix_angle`, `lead` (external gears); a ring's `inside_diameter`, `space_width`; a rack's `pitch_line_length`, `length`; a bevel gear's `pitch_angle`, `cone_distance`, `virtual_teeth`, `mate_teeth`, `mate_pitch_angle`, `shaft_angle`, `ratio` (its mate's teeth to its own), `mean_cone_distance`, `tooth_form` (`spherical_involute` for such teeth and a spiral bevel gear's), a spiral bevel gear's `spiral_angle` and `hand` (`left` or `right`), `outside_diameter` where its tips meet the back cone; cycloidal teeth's `tooth_form`, `addendum_rolling_diameter` and `dedendum_rolling_diameter` (listed in `computed` when worked out), without `pressure_angle`, `base_diameter`, `undercut` and `form_diameter`; a worm's `module` (axial), `normal_module`, `axial_pitch` (also `circular_pitch`), `starts`, `lead`, `lead_angle`, `diameter_factor`, `thread_thickness` (axial, at the pitch circle), with its pair `mate_teeth`, `mate_pitch_diameter`, `mate_outside_diameter`, `mate_face_width` (in `computed` when worked out), `centre_distance` and `ratio`; a worm wheel's `module` (transverse), `normal_module`, `lead_angle` and `helix_angle` (both the lead angle); a throated one's `throated`, `worm_starts`, `throat_diameter` (its tips in the middle plane), `outside_diameter` (at its faces), `root_diameter` (in the middle plane), `throat_radius` and `centre_distance` (its worm's), without `base_diameter`, `undercut` and `form_diameter`; a crown gear's `pitch_diameter`, `tooth_thickness`, `inside_diameter` and `outside_diameter` (the teeth's ends), `max_face_width` (the longest its pinion allows), `height` (its back to its tips), `mate_teeth`, `mate_pitch_diameter`, `mate_outside_diameter`, `mate_axis_height` (the pinion's axis above its back), `ratio`, with its pair `mate_face_width` (in `computed` when worked out), without `transverse_module`; a lantern gear's `pins`, `pitch_diameter` (the pins' circle), `pin_diameter`, `inside_diameter` (inside the pins), `outside_diameter` (the discs'), `rim` (the discs' thickness), `length` (its pins and discs along the axis), `pin_diameter` and `rim` in `computed` when worked out, without `transverse_module` and `pressure_angle`; a lantern gear's driver's `tooth_form`, `pitch_diameter`, `outside_diameter`, `root_diameter`, `tooth_thickness` (at the pitch circle), `mate_teeth` (the pins), `mate_pitch_diameter`, `pin_diameter` (in `computed` when worked out), `contact_ratio` (in pitches), without `transverse_module` and `pressure_angle`; a hypocycloid disc's `lobes` (also `teeth`), `pins`, `pin_circle_diameter`, `pin_diameter`, `eccentricity`, `outside_diameter` (its tips'), `root_diameter` (its valleys'), `ratio` (its lobes), with output holes `output_holes`, `output_circle_diameter`, `output_pin_diameter` and `output_hole_diameter`, with its pair `centre_distance` (the eccentricity), `rim` (the ring's wall), `mate_outside_diameter` and `mate_inside_diameter` (the pin ring's), `pin_diameter`, `eccentricity`, `output_circle_diameter`, `output_pin_diameter` and `rim` in `computed` when worked out, without `transverse_module` and `pressure_angle`; `section_area` (the transverse section's, without bore and hub); with `mesh_with` `centre_distance` (a crown gear's mesh: `pitch_plane_distance`, the pinion's axis from the crown's pitch plane), `mate`, `ratio`, `pitch_radii`; `error` when the values make no gear |
| `gear_link` | `gear` | `command`: the `add_motion_link` `link_gears` would run, or `reason` why it cannot |

### Pulleys > pulley

| Query | Fields | Result |
|---|---|---|
| `pulley_values` | `uid` (a pulley feature) or `def` (a definition as `add_feature` takes it, without `type`; [printed fit parameters](printing.md#printed-fit-parameters) named in it are evaluated at their defaults); `belt_lengths` (optional: catalogue belt lengths in mm) | `kind`, `tooth_width` (the toothed width), `length` (along the axis); `bore_diameter` (given, or a seated or placed pulley's from its shaft at the timeline marker, with `shaft_diameter` and the `seat` as `seat_frame` gives it); `flange_diameter` and `hub_diameter` (given or worked out, with flanges and a hub) and `computed` (those worked out, so that a panel shows them as computed until one is typed); with a profile `profile`, `pitch`, `pitch_line_offset`, `min_teeth`; the toothed kinds' `teeth`, `pitch_diameter`, `outside_diameter`, `root_diameter`; an idler's `diameter` (and `outside_diameter`); `section_area` (the toothed or running section's, without bore and flanges); with `belt_with` `center_distance`, `mate` (the other pulley's uid), `belt_length` (the belt's pitch length), `wrap_angles` (on the smaller and the larger pulley), `belt_teeth` (belt_length / pitch, with a profile), `teeth_in_mesh` (whole teeth on the smaller toothed pulley), `catalogue_length` (the nearest of `belt_lengths`, only when given); with a kept `belt_check` (by `uid`, as built) `belt_check`: `belt_check`'s answer for the two pulleys with `pulley`, or `{"pulley", "error"}` when the check cannot be made (not built, other components, not parallel, no shared belt), its catalogue `belt_lengths` of the query, else the library's or whole teeth as `belt_drive`'s; `error` when the values make no pulley or no belt |

### Placement by picked geometry > Gear Pair

| Command | Fields | Result |
|---|---|---|
| `add_gear_pair` | `first`, `second` (gear definitions as `add_feature`'s `def` takes them, without `type`, usually each with its `at` and a candidate's fields; the first may sit on a shaft of another component's occurrence by its `seat` with the `link`), optional `component`, `names` (`[first, second]`), `mesh_angle` (a crown gear's pinion, without `at`, placed by the mesh in that direction from the crown, `mesh_with.angle`; refused when the first is not a crown gear) | `uids`, `names`: both gears added in one undo step (`Add Gear Pair`), computed once, or, when either is refused, neither, the undo and redo steps staying as they were; the second gets `mesh_with: {"gear": <the first>}`, which turns it to engage (it must not have a `mesh_with` of its own, and since a gear on a `seat` is not placed by a mesh too, it is placed by `at` on geometry of its own component) |

The same pair can be made with two `add_feature`s and `merge_undo`
([Undo, revisions and the saved state](documents.md#undo-revisions-and-the-saved-state)):
read `undo_depth`, add the first gear, add the second with `mesh_with`
naming the first, merge back to the depth.

## Thread features on copies of another size

```json
[{"cmd": "add_feature", "def": {"type": "thread", "modeled": true,
  "faces": [{"body": "F1.b0", "face": "F2:hole0.wall"}],
  "thread": {"designation": "M10", "class": "6H"}}},
 {"cmd": "add_feature", "def": {"type": "rectangular_pattern",
  "objects": {"type": "features", "features": ["F2", "F3"]},
  "direction1": {"axis": "x", "quantity": 2, "distance": 25, "size_step": 80},
  "distance_type": "spacing"}}]
```

The copy is an M8 thread in a hole 0.8 times as wide.

## A custom thread's own profile diameters

```json
{"cmd": "add_feature", "def": {"type": "thread",
  "faces": [{"body": "F2.b0", "face": "F2:side0"}],
  "thread": {"standard": "custom"},
  "custom": {"designation": "M20x30", "major": 20, "pitch": 30},
  "diameters": {"major": 20, "minor": 10, "pitch": 15}, "modeled": true}}
```

and `custom.major` 35 cuts the same solid. The checks of such a thread:

## Third choice and lock nut threads

The thread table (`thread`, `hole`, hole callouts, `cam_thread_standard`,
`thread_sizes`) has every diameter and pitch of ISO 261:1998's table, the
trapezoidal sizes of ISO 2902 and ISO 2904 up to 300 mm, and the
trapezoidal threads of rolling bearings' lock nuts and sleeves (ISO 2982).
Of them, these came after the first table:

```json
{"cmd": "add_feature", "def": {"type": "thread",
  "faces": [{"body": "F2.b0", "face": "F2:side(c1)"}],
  "thread": {"designation": "M65x2", "class": "6g"}}}
```

Code: `core/model-leaves/data/threads.json` (`later` names the added
pitches in each size, `no_coarse` marks a size without a coarse pitch),
`core/model-leaves/src/features/thread_table.rs` (`addition`,
`needs_pitch`). Tests: that file's,
`core/model-tests/features-holes/src/clause_5_4_threads_7006_tests.rs`,
step 1 of `tools/ui-scripts/thread-size.mitcad-ui`.

## Sheet-metal bodies

A body's sheet `status` ([`sheet_state`](#sheet_state)) is `valid`, `invalid`
after an operation without a sheet adapter, or `blocked` when a failed
operation kept geometry but stops it being used as valid material. A sheet
feature on an invalid sheet (Unfold, a flange) fails naming the feature that
took the sheet meaning away and its reason in words, without internal ids,
and points to Sheet Cut; on a blocked sheet it names the failed feature. A
failed operation blocks only its intended sheet targets, whatever its type (a
Dogbone, a Finger Joint or a Move Face as a Fillet or a Hole), not the bodies
a Thicken thickens or the tools of a Combine's cut across components;
suppression, rollback and Undo remove that failure when it does not apply any
more. An automatic
participant set is a dependency even when empty. Assembly-scoped cuts track
target BodyUid ownership and exclusions. A design without sheet features
keeps ordinary solids. The sheet feature types are MCP model commands
(`add_feature`); the sheet queries are MCP read-only queries (each entry says
so).

#### Sheet-metal bodies > The folded sheet features

The folded sheet features (Flange, Bend, Fold, Corner Round, Corner Chamfer
and the others that follow a base Face) use `add_feature` and `edit_feature`,
ordinary parameters, preview, Undo and persistence. They consume a valid
native sheet; an invalid or blocked upstream sheet is an error. Body
references edit their component definition, including all occurrences of
that definition. Geometry, semantic domains, ownership and body consumption
publish atomically. A failed or disconnected folded result publishes no
partial pieces and blocks only the intended input sheets.

#### Sheet-metal bodies > Bend reliefs

**Refusals in words.** A `rectangular` or `round` bend relief (or a saved
`tear` slot) whose width or depth is not above 0 is refused, by the feature
where an end lies inside material and by the rules' check: `A Rectangular bend
relief needs a width and a depth above 0. Give it a size, or choose Tear for a
relief that removes no material.` (Round likewise). `add_feature`, and an
`edit_feature` whose stored definition had no such relief, refuse `tear` as a
bend relief: `The saved designs' Tear slot is no longer available for new bend
reliefs. Choose Rectangular, Round or Tear (the type slit), which removes no
material.`

### Feature definitions > sheet_rules

```json
{"cmd": "add_feature","def":{"type":"sheet_rules","thickness":1,
 "bend_radius":2,"allowance":{"type":"k_factor","k":0.4},
 "reference_side":"front","bend_relief":{"type":"round","width":1,"depth":3},
 "corner_relief":{"type":"rectangular","width":1,"depth":3}}}
```

`flange_corner_relief`: `add_feature` and `edit_feature` of `sheet_rules` set
it to true unless the definition gives `false`. Rules saved without it keep
their flange corners without that relief until the rules are edited. A Flange
cuts the rules' corner relief at its corners with other bends only while it is
true, and only when the rules' process is metal (or left out); the relief
follows rule edits on recompute ([`sheet_corner_relief`](#sheet_corner_relief)).
Imported designs set it to false and keep the file's corners. The walls of a
flange on several edges still meet by their miters and corner gaps.

### Feature definitions > sheet_face

```json
{"cmd": "add_feature","def":{"type":"sheet_face","rules":"F2",
 "profiles":[{"sketch":"F1","region":"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}]}}
```

| Field | Meaning |
|---|---|
| `rules` | The rules feature's uid; in `add_feature` and its `preview` also an inline rules definition (below). |
| `profiles` | Closed regions of one sketch (`{"sketch", "region"}`). |
| `body` | Optional: a sheet body the Face joins, in a panel's plane or (with `bend_edges`) by a bend. |
| `panel_slots` | The settled panel slots of the profiles (`{"profile", "slot"}`), written by the model. |
| `thickness_side` | `"default"` (left out when saved), `"flipped"` or `"symmetric"`. |
| `bend_edges` | `true` with `body`: a face in no panel's plane joins the sheet by a bend. |

#### Feature definitions > sheet_face > Face: joined in a panel's plane

```json
{"cmd": "add_feature","def":{"type":"sheet_face","rules":"F2","body":"F3.b0",
 "profiles":[{"sketch":"F4","region":"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}]}}
```

A Face with `"body": "F3.b0"` whose sketch lies on the front or back surface
of a planar panel of the body is joined to that sheet in the panel's plane: it
uses the body's rules, and its regions are added to that panel's material
through the thickness (one union, so the regions must touch or overlap the
panel; touching several coplanar panels is refused). The added material has
no panel identity of its own: its sketch curves are the panel's boundaries
(lineage), as a coplanar join leaves no seam. Such a face takes the panel's
thickness and refuses any thickness side but the default: `a face joined in
the plane of a panel takes the panel's thickness; leave its thickness side at
the default`. A face in a panel's plane is joined there whatever `bend_edges`
says.

#### Feature definitions > sheet_face > Face: Bend Edges

```json
{"cmd": "add_feature","def":{"type":"sheet_face","rules":"F1","body":"F3.b0",
 "bend_edges":true,"profiles":[{"sketch":"F6","region":"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}]}}
```

With `body` and `bend_edges: true`, a face whose sketch is in no panel's plane
is joined to the sheet by a bend of the rules' radius (Bend Edges). Without
`body` it is refused: `Bend Edges join a face to a sheet: choose the sheet the
face joins`.

#### Feature definitions > sheet_face > Face: rules of its own

```json
{"cmd": "add_feature","def":{"type":"sheet_face",
 "profiles":[{"sketch":"F1","region":"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}],
 "rules":{"thickness":"2 mm","bend_radius":"1 mm","allowance":{"type":"k_factor","k":0.44},
          "reference_side":"front","bend_relief":{"type":"round","width":1,"depth":2},
          "corner_relief":{"type":"round","width":1,"depth":2}}}}
```

In `add_feature` and its `preview`, a `sheet_face` whose `rules` is a rules
definition (`type` `sheet_rules` may be left out) adds a `sheet_rules` feature
just before the Face and the Face using it: one undo step named after the Face
(`Add SheetFace1`), one recompute, the Face's `uid` and `name` and the rules'
`rules` uid in the answer. The preview evaluates both on a copy and reports the
Face. A saved Face always refers to its rules by uid; `edit_feature` takes no
inline rules (editing the rules is editing their feature, which every Face
using them follows).

### Feature definitions > sheet_bend

Bend joins two straight boundaries of sheet panels with a bend: two panels
of one body at a shared coplanar seam, two separate sheet bodies whose
ports are already placed, or two parallel panels of separate bodies by a
jog of two opposite bends (a double bend). It is an ordinary feature
(`add_feature`, `edit_feature`, parameters, preview, Undo, saved with the
design) and works on a valid sheet, as the other folded sheet features do
([Sheet-metal bodies](#sheet-metal-bodies)).

### Feature definitions > sheet_contour

Contour Flange without an edge: a new sheet bent along an open chain of
sketch lines. The Contour Flange command (Sheet Parts › Create, after Flange)
makes a `sheet_contour` when no edge is picked; on an edge of an existing
sheet the same section is a [sheet_contour_flange](#sheet_contour_flange) on
that sheet. It has `add_feature` and `edit_feature`, ordinary parameters,
preview, Undo and persistence. Its rules are taken as a Face takes them
([sheet_face](#sheet_face)): a `sheet_rules` uid, or the rules' definition
inline (a `sheet_rules` feature is added just before it in the same undo
step). The geometry and its conventions are in
[docs/sheet-metal.md](../../../../docs/sheet-metal.md#implementation-notes-mitcad461).

- **New Component** (`new_component`): the sheet bodies go into a new
  component placed in the feature's own, as an Extrude's New Component; the
  rules and the sketch stay where they are. The bodies' sheet states go with
  them (their owner is the new component) and keep naming the rules, which a
  sheet feature reads wherever they are. A Flange, a Hem or another sheet
  feature on such a body is added in the new component (`add_feature`'s
  `component`; the application's Flange and Hem activate that component on
  the pick), as any feature on that component's bodies; added in the
  feature's own component it fails, the body not being one of that
  component's.

### Feature definitions > sheet_lofted_flange

Lofted Flange: a sheet-metal transition made directly as sheet between two
sketch profiles (ducts, hoods, hoppers), with `add_feature` and
`edit_feature`, ordinary parameters, preview, Undo and persistence. Its rules
are a `sheet_rules` uid or the rules' definition inline, as a Face's. The
geometry and its conventions are in
[docs/sheet-metal.md](../../../../docs/sheet-metal.md#lofted-flange-mitcad2512).

### Feature definitions > sheet_punch

Punch places a form at points of one flat face of a sheet-metal body, one
form at each point: a form of the built-in library (a louver, a dimple, a
knockout, a lance or a flanged hole) or a form of the user's own made as a
component, as a rule a library part inserted with options, whose options
are then the form's sizes. It works with `add_feature` and `edit_feature`,
ordinary parameters, preview, Undo and persistence. The geometry and its
conventions are in
[docs/sheet-metal.md](../../../../docs/sheet-metal.md#punch-mitcad3121).

### Feature definitions > sheet_bead

Bead presses stiffening ribs into a flat face of a sheet-metal body along
lines and arcs of a sketch on that face, with `add_feature` and
`edit_feature`, ordinary parameters, preview, Undo and persistence. The
geometry and its conventions are in
[docs/sheet-metal.md](../../../../docs/sheet-metal.md#bead-mitcad2645).

### Feature definitions > sheet_perforate

Perforate cuts round holes on a grid through a sheet-metal body, as a
developed cut with every bend open, with `add_feature` and `edit_feature`,
ordinary parameters, preview, Undo and persistence. The geometry and its
conventions are in
[docs/sheet-metal.md](../../../../docs/sheet-metal.md#implementation-notes-mitcad461).

### Feature definitions > sheet_convert

Convert to Sheet Metal: a body becomes a sheet of the rules, keeping its
uid. `face` is the first panel's front (slot 0), the material behind it; it
stays where it is. It takes its rules as a Face does: a `sheet_rules` uid,
or the rules' definition inline (a `sheet_rules` feature is then added just
before it in the same undo step). It is added and changed with
`add_feature` and `edit_feature`, takes ordinary parameters, previews,
undoes and is saved with the design; the geometry and its conventions are
in [docs/sheet-metal.md](../../../../docs/sheet-metal.md#implementation-notes-mitcad461).
The feature takes one of four routes, by the body and the fields given:

- with `bends`: the planar faces reached from `face` across the picked
  edges are the panels, each picked edge the virtual sharp of a bend
  ([Convert to Sheet Metal: a plate and picked bends](#convert-to-sheet-metal-a-plate-and-picked-bends));

- without `bends`, on a plate of the rules' thickness behind a planar face:
  the plate becomes one panel (same subsection);

- without `bends`, on a body that is no plate of the picked face: the bends
  the body has formed as cylindrical faces are found and kept
  ([Convert to Sheet Metal: across formed bends](#convert-to-sheet-metal-across-formed-bends)),
  walls that meet without a bend are ripped, hardware is set aside and
  countersunk holes are developed at one diameter
  ([Convert to Sheet Metal: walls that meet, items set aside and countersinks](#convert-to-sheet-metal-walls-that-meet-items-set-aside-and-countersinks));

- `face` on a cylinder or a cone, or `development` `triangulated`: the
  curved face is developed exactly
  ([Convert to Sheet Metal: cylindrical and conical faces](#convert-to-sheet-metal-cylindrical-and-conical-faces),
  [Convert to Sheet Metal: mitred gores and eccentric cones](#convert-to-sheet-metal-mitred-gores-and-eccentric-cones))
  or approximately
  ([Convert to Sheet Metal: approximate development by triangulation](#convert-to-sheet-metal-approximate-development-by-triangulation)).

```json
{"type":"sheet_convert","rules":"F1","body":"F5.b0","face":"F5:side(c1[c12,c4])",
 "bends":["E{F5:side(c1[c12,c4])|F5:side(c12[c10,c1])}"],"radius":3}
```

| Field | Meaning |
|---|---|
| `rules` | The sheet's rules: a `sheet_rules` uid, or the rules' definition inline. |
| `body` | The body converted; it keeps its uid. |
| `face` | The first panel's front (slot 0): a planar face, or a cylindrical or conical one (or a surface within 1e-6 mm of one). |
| `bends` | Edges between two planar faces that become bends (none: no picked bends). |
| `radius` | The bends' inside radius in place of the rules'. |
| `rips` | Edges picked as rips; each must be an edge the conversion rips anyway (below). |
| `corner_gap` | The gap between the faces at a rip, and the strip left out where a closed curved face is opened; default the rules' thickness, above 0. |
| `miter` | How the faces meet at a rip: `bisect` (default), `earlier_runs_past` or `later_runs_past` (earlier and later in the order the faces are reached). |
| `development` | `exact` (default) or `triangulated`. |
| `triangles` | The triangles of a `triangulated` development: a whole number from 2 to 4000, default 64. |
| `faces` | Further faces developed with `face` by triangulation; refused without `triangulated`. |
| `countersinks` | The diameter a countersunk hole through the sheet is developed at, without `bends`: `smallest` (default) or `largest`. |

### Feature definitions > finger_joint

```json
{"cmd": "add_feature","def":{"type":"finger_joint","bodies":["F1.b0","F2.b0"],
 "finger_width":12,"clearance":0.1}}
```

### Feature definitions > t_nut_slot

```json
{"cmd": "add_feature","def":{"type":"t_nut_slot","body":"F7.b0","face":"F7:side1",
 "mating_body":"F8.b0","screw_diameter":3,"slot_length":12,"nut_width":5.5,
 "nut_thickness":2.4,"nut_distance":6}}
```

From the planar end face `face` of `body`, both through the plate's
thickness:

### Commands > sheet_flange_profile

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

## Sheet process profiles

```json
{"cmd": "add_feature","def":{"type":"sheet_rules","process":"board","flute":"C",
 "thickness":4,"bend_radius":0.5,
 "allowance":{"type":"crease_table","rows":[
   {"thickness":4,"flute":"C","direction":"across","deduction":3.2},
   {"thickness":4,"flute":"C","direction":"along","side":"inner","allowance":5.1}]},
 "kerf":0.1,"reference_side":"front",
 "bend_relief":{"type":"round","width":1,"depth":2},
 "corner_relief":{"type":"round","width":1,"depth":2}}}
```

The [sheet_rules](#sheet_rules) fields of the profile:

### Insert Sheet Parts > The Sheet Rules Library

**Choosing library rules.** The `rules` a sheet feature is added with (those
that take new rules inline: `sheet_face`, a sheet of its own from
`sheet_contour_flange`, `sheet_contour_roll`, `sheet_lofted_flange`,
`sheet_bump_bend` and `sheet_convert`) and a `sheet_rules` definition itself
may name them:

```json
{"cmd": "add_feature", "def": {"type": "sheet_face",
 "profiles": [{"sketch": "F1", "region": "r{…}"}],
 "rules": {"library_rules": {"library": "user", "id": "t0123456789ab",
                             "project": "<project folder>"}}}}
```

Such a command is of the file IO class. The model adds a `sheet_rules`
feature with a full copy before the feature, in its undo step, named as the
library's rules (`Shop 1.5 (2)` when the design has that name); for a
`sheet_rules` definition the query `default_feature_name` says that name
beforehand ([The name a feature takes by
default](core.md#the-name-a-feature-takes-by-default)). `library_rules` gives every value, so other fields
beside it are refused; `project` is needed only for `project`. The copy
keeps where it came from:

## Components and occurrences

- **One timeline.** Every feature belongs to a component: the active one
  when it is added (or `component` of `add_feature`). A feature works on
  the bodies of its own component, in that component's coordinates: a
  body of another component fails the feature (`body F3.b0 (from
  Extrude2) belongs to Component1; …`), and a sketch or construction
  geometry of another component is refused when the feature is added.
  Sketch planes and projections, and a combine's tools, may name another
  component's geometry with where it was picked ([Geometry of other
  components](sketch-projections.md#geometry-of-other-components)).

### Components and occurrences > Ids of deleted items after a reload

`add_feature` with a `uid` still gives the feature that uid. Code:
`core/model/src/document/parameter_numbers.rs`, and
`core/model/src/file/parameter_numbers.rs` for a file that is replaced.

## Assembly cuts

- **Where the cut lies on the part** is kept with the scope:
  `cut_scope.frames`, one `{"component", "occurrence", "transform"}` per
  included occurrence it machines, the transform from the cut's
  coordinates (its component's at the context occurrence) into the
  machined component's. `add_feature` and `edit_feature` fill in the
  frames missing from where the occurrences are at the cut's place in the
  timeline (an edit: where its last evaluation saw them) and drop those of
  occurrences not included. The removed material then stays where it is
  on the part whatever moves the part afterwards: joints and Drive Joint,
  drags, motion studies. A scope without frames (written by hand)
  machines where the occurrences are at the cut.

### Moving items between components > Moving features into components

| Query | Fields | Result |
|---|---|---|
| `move_to_component` | as the command, without the top-level `name` and `names`: `component`, `bodies`, `features`, `groups`, `together`, `source_occurrence`, `destination` | `component`, `name`, `everything`, `bodies` (the component's at the marker: `uid`, `name`), `hybrid_assembly`, `groups` (`bodies` with names, `features` with `uid`, `name`, `type`), `conflicts` (`feature`, `name`, `groups` (indices), `staying` bodies, `message`), `together` (the expanded groups, or null), `problems` (with `destination`, also its refusal reason), `destinations` (one row per placed component context, the root included: `component`, `name`, `occurrence`, `path`, `parent_occurrence`, `eligible`, `reason`, `can_create`, `create_reason`), `keep_together` (the requested boolean) |
| `feature_references` | `def` (a definition as `add_feature` takes it) | `features` it refers to, `components` they are in |

### Pocket Insert > Pocket Insert definition: pocket_insert

`add_feature`, `edit_feature` and their previews take a `pocket_insert`
definition. The feature seats the picked part occurrence with a rigid
joint, cuts its pocket into the target and opens a sideways insertion
slot. All three are computed as one timeline feature and undo step.

### Joints > The component that holds the picks

A joint, an as-built joint, a rigid group or a constraint set moves,
joins or holds only the units of its own component. Made in a
sub-assembly, it cannot place that sub-assembly in its parent; made in
the parent (`add_feature`'s or `add_joint`'s `component`), the same joint
moves the sub-assembly's occurrence whole, its own joints and rigid
groups kept ([What a joint moves in a
sub-assembly](#what-a-joint-moves-in-a-sub-assembly)). The `joint_holder`
query finds the lowest component that holds every pick, so that the
application can offer it (app/COMMANDS.md and app/COMMANDS-2.md, "The
component that holds the picks"):

| Query | Fields | Result |
|---|---|---|
| `joint_holder` | `occurrences` (two or more: each pick's occurrence path from the root, uids or names; `""` for the root's own geometry), `component` (the one compared with it; the active one when left out) | `component` (the holder's uid) and `name`, `path` (the occurrence path from the root that places it, uids; `""` for the root), `active` and `active_name` (the component compared), `relation`, `picks` (per pick, in order: `path` from the holder, `top` the holder's top-level occurrence it lies in, null for the holder's own geometry, `occurrence` its name, `name` its component's name, the holder's for its own geometry), with `inside` also `whole` (a component name) and `whole_occurrence`; `error` when no joint joins the picks even there; `editable`, `linked`, `linked_name` and `flexible` ([The holder in a linked design](#the-holder-in-a-linked-design)) |

- `relation`: `same` (the compared component is the holder), `inside`
  (it is placed under the pick of `whole_occurrence`: a joint made in it
  moves only its own parts, one made in the holder moves `whole` as a
  whole), `above` (it holds the holder: every pick lies in one of its
  top-level occurrences, which a joint made in it moves only whole) or
  `apart`.

- `error`, in words: every pick on one occurrence (`both picks are on
  Pin:1: a joint joins two different components`). A rigid group that
  joins both sides in the holder is not found here: the joint's recompute
  says so (`both sides move as one (a rigid group joins …)`).

- Refused: fewer than two picks, a path that does not lead from the root
  (`no occurrence Frame:1/X`).

```json
{"query": "joint_holder", "occurrences": ["Roller:1/Shaft:1", "Frame:1"]}
{"component": "C0", "name": "Root", "path": "", "active": "C1", "active_name": "Roller",
 "relation": "inside", "whole": "Roller", "whole_occurrence": "O1",
 "picks": [{"path": "O1/O2", "top": "O1", "occurrence": "Roller:1", "name": "Roller"},
           {"path": "O5", "top": "O5", "occurrence": "Frame:1", "name": "Frame"}]}
```

### Rigid groups > Rigid group command

- **Recorded.** `add_rigid_group`, `add_feature`, `add_feature_at`,
  `edit_feature`, `edit_features` and their previews give a
  `rigid_group` without `relative` its members' placements at the marker.
  An edit that keeps the same members in the same order keeps the record
  the group has; a definition that gives `relative` keeps it (one per
  member after the first, rigid, or the feature fails). Imported groups
  are added the same way.

### Assembly poses and positions > Assembly Pose

| Command | Fields | Result |
|---|---|---|
| `set_assembly_pose` | `occurrence` (a path from the root, `O1/O3` or `Hinge:1/Arm:1`, or a uid or name), `on` (both required) | `occurrence` (its path of names), `assembly_pose` (`on`, `posed`, `joined`); the occurrence's Assembly Pose turned on or off: off, a posed occurrence shows where it is built (its pose kept for the next on), and a joined one where it was before the first joint, constraint set or rigid group placed it (`Recomputed::as_built`); on, its pose or where the joints place it |
| `pose_occurrence` | `occurrence` (as above), `by` (a transform in the design's coordinates, rows or `{translation, rotation}` as `create_component`'s, an angle with its unit too; a rotation and a translation only) (both required) | `occurrence`, `assembly_pose`; an unjoined occurrence moved by `by` from where it is shown: its pose, its Assembly Pose on |
| `reset_assembly_pose` | `occurrence` | `occurrence`, `assembly_pose`, `reset` (false when it had no pose); the pose taken away, the occurrence shown where it is built, its Assembly Pose still on |
| `pose_by_move` | `def` (a `move_occurrence` definition: `occurrences` and `transform`; required), `component` (the component the Move would be in, uid or name; the active one when left out) | `posed` (uids), `names`; Pose Component: the occurrences the definition moves, each posed where its preview puts them (as `pose_occurrence` poses it), without adding the Move; an occurrence the definition does not move is not posed. Its preview (`preview` with this command) is the Move's `add_feature` preview |

### Motion links > Motion link commands and queries

- **`add_feature` and `edit_feature`** take the definition as it is (its
  offset as given, zero without one).

### Flex items > The Flex feature: flex

- `links`, `datum_links`: the occurrence links of bodies and of
  construction features, sketches or derived parts (by their mount frames,
  `{"mount": "F7:mount(end_b)"}`) of other components that nodes are
  attached to, as a construction plane's (a body's or a feature's uid to
  `{"source", "target"}` paths). A caller need not write them: a node's
  `on` or `port` may say where the geometry was picked, with
  `occurrence` (the occurrence path to its component) and `context`
  (optional: the path the item's component is seen at), as
  `sketch.project` takes them ([Geometry of other
  components](sketch-projections.md#geometry-of-other-components));
  `add_feature`, `edit_feature`, their previews and the node commands
  turn those into the links, and the stored reference is the plain one.
  The `flex.*` commands drop a link that no node uses.

### Flex items > Flex commands and queries

The item is made with `add_feature` and a `flex` definition, and may be
changed whole with `edit_feature`; both have their preview
([Preview](core.md#preview)), which the `flex` query reads with
`"preview": true` for the route under the pointer. For pointer moves and
node drags the previewed definition carries `"route_only": true`: the
nodes are placed and the route is worked out (by the same router, with
what it keeps between calls), and no solid is built, so the preview has
no body and costs the route alone. That route is a quicker, rougher
one: its points at the coarser steps only, with fewer of the passes that
bend it within its limits (the item, and its preview without
`route_only`, take the full route). The `flex` query's `preview` then
gives the nodes, the polyline, the frames, the length and the problems
with their places. `route_only` in a command that is not a preview is
refused (`route_only is for a previewed flex item: preview the command,
or leave it out`).

| Query | Fields | Result |
|---|---|---|
| `flex` | `uid` (needed unless `preview`); `preview` (default false: true reads the previewed definition's evaluation instead, the uid left out for a previewed `add_feature`; refused when no flex item is being previewed); `frames` (default false) | [The flex query's answer](#the-flex-querys-answer) |
| `flex_items` | | every Flex item before the timeline marker, in timeline order: `{"uid", "name", "item" (its name), "type" (its origin's id, when it has one), "body", "length", "length_parameter" (the name of the parameter that holds it), "mass" (grams, when the item has a mass per length: the length in metres times the grams per metre), "warnings" (how many)}`; the rows of a cut list. The `parts_list` query's row of an item's body has the item's name as its `designation`, and `flex` (the item's uid), `length` and `flex_type` (its origin's id) beside it; the body's computed properties have its `Length` |
| `end_ports` | `feature` (optional: only that Pipe's or Flex item's), `body` (optional: only the ports of that body, the one under the pointer; only its faces are looked at), `occurrence` (optional: the path the ports' component was picked at, as a node's `on`), `context` (optional, with `occurrence`: the path `component` is seen at; its first when left out), `component` (optional, with `occurrence`: the component of the item that will use the ports, uid or name; the active one when left out) | [End ports](#end-ports) |

## Joints named after their type

A new Joint is named `Joint<n>` and a new Motion Link `MotionLink<n>`
unless the command asks for a name by type. `add_feature`, `add_joint` and `add_motion_link`
take **`name_by_kind`** (default false): without a `name`, a Joint is
named after its kind and a Motion Link after its coupling, with a number:

| Feature | Type | Word |
|---|---|---|
| Joint | `rigid`, `revolute`, `slider`, `cylindrical`, `pin_slot`, `planar`, `ball` | `Rigid`, `Revolute`, `Slider`, `Cylindrical`, `PinSlot`, `Planar`, `Ball` |
| Motion Link | `gear`, `rack_pinion`, `screw`, `ratio`, `cam` | `Gears`, `RackPinion`, `Screw`, `Ratio`, `Cam` |

`edit_feature` takes **`follow_kind`** (default false): when the edit
changes a Joint's kind or a Motion Link's coupling and its name is
automatic (`Joint<n>`, `MotionLink<n>`, or the old type's word and a
number), it is renamed after the new type in the edit's undo step (the
step is `Edit Rigid1`). The word is replaced and the number kept when that
name is free (`Revolute1` → `Rigid1`, `Joint3` → `Rigid3`); else the new
word's next name (`Rigid2` while `Rigid1` exists). A name the user gave
(`Hinge`, or a word that is not the old type's) stays; an edit that keeps
the type renames nothing. The preview's `add_feature` and `edit_feature`
take both fields and leave the names as they are.

## Asking before moves off constraints

```json
{"cmd": "set_constraint_questions", "ask": true}
{"cmd": "add_feature", "component": "Frame",
 "def": {"type": "move_occurrence", "occurrences": ["O3"],
         "transform": {"type": "translate_xyz", "x": 145, "y": -200, "z": 0}}}
{"query": "constraint_question"}
→ {"ask": true, "message": "This change moves components off 2 rows of assembly constraints that hold now.",
   "breaks": [{"set": "F4", "set_name": "Constraint1", "row": 1, "type": "align",
               "component": "C1", "component_name": "Frame", "by": "F6", "by_name": "Move2",
               "occurrences": ["Second:1"], "paths": ["O3"]}, …]}
{"cmd": "break_constraints", "command": {"cmd": "add_feature", "component": "Frame", "def": {…}}}
→ {"uid": "F6", "name": "Move2", …}
```

The application tells the document to ask (app/COMMANDS.md, "Asking before
moves off constraints") and shows the question;
Continue sends `break_constraints`.

### Mount Component > Editing and keeping a mount up to date

  - `pattern` is a Rectangular, Circular or Path Pattern or a Mirror
    definition of components (as `add_feature` takes it) whose objects are
    the mounted component's occurrence alone. The model works it out as
    the feature would place its copies, then takes the feature out again:
    no pattern feature stays in the timeline.
  - Each copy's face frame is where the pattern puts the component's face
    frame. It must land on a side of a profile placed with the Build tab: a
    side frame (a slot, a member's face or a side's middle) that it faces,
    on that side's plane (within 0.01 mm, the component's lift on rivet
    nuts included) and within the profile's body along it; of a side's
    slots and middle the one across which it is nearest the original's
    Across. The copy is then a Paste New of the component, mounted there
    with the original's fields: its own `side`, `at.occurrence` (the
    profile), `at.offset` from the original's `from`, `across` and `rotate`
    (in quarter turns; Flip kept), its own joint, linked points, holes and
    hardware. Each copy is checked to lie where the pattern put it (0.01
    mm).
  - Copies that all land on the original's own side, Across and turn, the
    k-th k times one spacing further along: Build's repeat,
    `build_mount_edit` with `repeat` `{"count": copies + 1, "distance":
    spacing}` (a Pattern on Path along the profile, or a Rectangular
    Pattern along it), editable as one set. Any others (a Circular Pattern
    about the profile's axis puts one on each side, a Mirror across a
    plane through the profile's axis one on the opposite side, across a
    plane of the frame one on the mirrored profile) are the original's set
    (each copy's `set`): `build_remove` with `set` takes them all;
    `build_mount_edit` with `repeat` on such a set is refused in words
    (`the copies of <name> were mounted by a pattern, not repeated along
    its profile: ...`).
  - Mirrored copies are the same component, not mirror images: the
    pattern's copy is made rigid as Mirror of components makes it
    (`component_pattern.rs`), and the copy is mounted turned so.
  - Refused in words, nothing changed: another feature type (`... not by
    box`), a pattern that fails or makes no copies of the component, a
    pattern of other components too, a copy that lands on no side of a
    profile (`copy 2 of Bracket lands on no side of a profile: ...`) or is
    turned off the quarter turns on its side, a copy in a set (`pattern
    the set's first mount`), a pattern that puts the copies of a repeated
    set's first mount elsewhere than along its profile.
  - One undo step `Pattern <name>` (`Edit <name>` when it is Build's
    repeat); the answer is `build_mount`'s, `copies` the original first.

### Feature definitions > Convert Mesh: mesh_convert

A `mesh_convert` feature (`features/mesh_convert.rs`, the conversion
adapted from SolidCraft in `third_party/solidcraft/mesh_convert.rs`; the
application's Convert Mesh panel, and Insert Mesh's Convert to solid)
rebuilds a mesh body as a solid, with `add_feature` and `edit_feature`,
ordinary parameters, preview, Undo and persistence. In its default, the
analytic mode, it takes a mesh of one profile extruded straight (a
constant-section part from an STL or OBJ file) and rebuilds it as a solid
of planar and cylindrical faces; its [Faceted solid](#faceted-solid) mode
takes any closed mesh.

#### Feature definitions > Convert Mesh: mesh_convert > Faceted solid

With `"mode": "faceted"` the feature takes any closed mesh (a printed
part's STL file, not only a straight-extruded profile) and makes a **new
solid body** of planar faces (`features/mesh_convert/faceted.rs`):

- **The mesh body** stays as it was. `add_feature` (also at a timeline
  position) hides it in the same undo step (`document/mesh_convert.rs`),
  and refuses a faceted conversion that fails with `ConvertMesh1: <the
  reason>`, so that nothing changes and the mesh body stays shown.
  Editing, suppressing or deleting the feature later leaves the mesh
  body's visibility as it is. A Show When condition on the mesh body
  (`visible_when`) stays, but while a faceted conversion of the body is in
  the timeline (suppressed or not) it does not show the body, and the
  body's `warnings` (query `bodies`) say `show when: not followed while
  ConvertMesh1 replaces this mesh body`; once the feature is deleted, or
  edited to the analytic mode, the body follows the condition again.

## Mesh tools for reverse engineering

The mesh edits are features in the timeline, as [Convert
Mesh](#convert-mesh-mesh_convert)'s Faceted solid is: each makes **new
bodies** of the mesh bodies it starts from and leaves them as they were,
and `add_feature` (also at a timeline position) hides them in the same
undo step (Combine hides its target and its tools, Align the mesh it
moves, not the target) and refuses a feature that fails with its reason,
so that nothing changes (`document/mesh_convert.rs`; a Show When
condition on the mesh body stays and is not followed while the edit is
in the timeline, as for Convert Mesh). A body that is no mesh body is
refused in words ("Decimate works on mesh bodies (triangles from an STL,
OBJ or 3MF file); the body picked is not one", `Smooth works on mesh
bodies …`; the body's uid only in the error's detail for agents). What a
feature did is its information (the `infos` of the feature query), in
words; where it gives a line for each kind of change, each line is a
whole message, for one and for several. A new mesh body's one face is
`<feature>:import(<n>)`.

## Kerf Cuts: `kerf_cuts`

| Query | Fields | Result |
|---|---|---|
| `kerf_cuts` | `uid` (a Kerf Cuts feature), or `preview: true` for the previewed `add_feature` or `edit_feature` | `uid`, `name`, `status` and `error` (not with `preview`), and from the last evaluation, also of one whose cut failed after the layout: `count`, `kerf_width` (at the face), `included_angle_deg`, `per_side_deg`, `spacing` and `wood_between` (null for one kerf), `centers` (from the end), `gap_at_target` (how open each kerf still is at the target), `outside_radius`, `inside_radius`, `angle_deg`, `arc_length`, `thickness`, `depth`, `board_length` and `warnings`. Refused: `preview` with no Kerf Cuts being previewed (`no Kerf Cuts feature is being previewed`), a `uid` that is no Kerf Cuts (`F2 is not a Kerf Cuts feature`) |

## Bend Board: `bend_board`

| Query | Fields | Result |
|---|---|---|
| `bend_board` | `uid` (a Bend Board feature), or `preview: true` for the previewed `add_feature` or `edit_feature` | `uid`, `name`, `status`, `fixed` and `error` (not with `preview`), and from the last evaluation `bends`, `hinges` and `axis`, below. Refused: `preview` with no Bend Board being previewed (`no Bend Board feature is being previewed`) |

## Flatten Board and Bend Again: `flatten_board`, `bend_again`, `switch_board`

- It adds a Flatten Board or a Bend Again to the body's component and answers
  `{"added": "F5", "status": "ok"}`, with `warnings` as `add_feature` gives
  them.

- A switch that would fail adds nothing: the command is refused with the
  feature's message (`Box2 joins wood across the bend of KerfCuts1: join it to
  one side of the bend`), and the design and its undo and redo steps stay as
  they were. Only the switch's own failure refuses it, not that of another
  feature. (`add_feature` of either type keeps a feature that fails, as of any
  type.)

## Support Regions: support_regions

```json
{"cmd": "add_feature", "def": {"type": "support_regions", "body": "F2.b0",
  "regions": [
    {"state": "enforcer", "profiles": [{"sketch": "F30", "region": "r{c1}"}]},
    {"state": "enforcer", "faces": ["F5:split(...)#1"]},
    {"state": "blocker", "faces": ["F2:start(r{...})"]}]}}
```

## Print Regions: print_regions

A `print_regions` feature paints areas of a solid or mesh body for
multicolour 3D printing, or splits the body into closed pieces printed on
their own. A feature added with `add_feature`; it makes new mesh bodies
of the body and leaves it as it was, hidden in the same undo step, as the
mesh edits do
([Mesh tools for reverse engineering](import-export.md#mesh-tools-for-reverse-engineering)).

```json
{"cmd": "add_feature", "def": {"type": "print_regions", "body": "F3.b0",
 "regions": [
   {"color": [0.86, 0.16, 0.16], "picks": [
     {"height": {"from": 3, "to": 7}},
     {"angle": {"seed": [5, 5, 10], "angle": 0.35}, "remove": true}]},
   {"color": [0.16, 0.36, 0.86], "picks": [
     {"lasso": {"normal": [0, 0, 1], "points": [[0, 0, 12], [5, 0, 12], [5, 10, 12]]}},
     {"brush": [[10, 5, 5], [10, 6, 5]]}]}],
 "radius": "2 mm", "split": false}}
```

## Printable bearings

| Query | Fields | Result |
|---|---|---|
| `bearing_values` | `uid` (a bearing feature) or `def` (a definition as `add_feature` takes it, without `type`; a [printed fit](#printed-fit-parameters) name the design does not have yet is read as its default) | `element`, `designation`, `bore`, `outside_diameter`, `width`, `flange`, `element_diameter`, `element_count`, `max_elements`, `pitch_diameter`, `radial_clearance`, `axial_clearance`, `element_gap`, `chamfer`, `min_wall`, `flank_angle`, `min_gap` (the least normal gap between an element and a race), `inner_wall`, `outer_wall` (null for a body's own race), `element_wall` (an element's thinnest), `hold` (how far an element reaches past its ridge, lips or lands), `max_overhang`, `raceway_depth`; a dumbbell's `waist_diameter`; airsoft `cage` (`ring`, `width`, `pocket_diameter`) and `purchased` (`designation`, `quantity`); with `groove` `groove` (`diameter`, `race`: `outer` or `inner`); with `seat` `seat` (as the `seat_frame` query gives it), `shaft_diameter` (the shaft's or the hole's) and `fits` (the designations within `fit_clearance`, the nearest first); `component_name` with `new_component`; `error` when the values make no printable bearing (then only `element` beside it). It changes nothing in the document |
| `bearing_sizes` | `fit` (`bore` for a shaft, `outside` for a hole) with `diameter` and `clearance` (0.5 mm), or neither; `series` (optional) | `sizes`: `designation`, `series`, `bore`, `outside_diameter`, `width`, `flange` (`diameter`, `thickness`, or null); with `fit` those within `clearance` of `diameter`, the nearest first |

## Printed fit parameters

An explicit feature-field expression referencing one of these names
creates the missing user parameter with its default, unit and a comment
describing the fit and the printer quality that affects it. Creation and
`add_feature` or `edit_feature` share one undo step: undo removes both,
redo restores both, and a rejected command leaves neither behind.
Previews use a private definition-state copy; canceling a panel adds no
parameters. An applied feature with a geometry error keeps the parameters
its definition uses, like other applied features.

## Infill Zones: infill_zones

An `infill_zones` feature gives zones of a solid or mesh body infill
densities of their own, for the slicer. The feature changes no geometry:
the body stays as it is. A print strength study's
[`use_simulation_infill`](simulation.md#simulation-an-optimized-infill)
makes it, a 3MF import of a slicer's modifier volumes makes it, and it can
be written with `add_feature` and `edit_feature`. Code:
`core/model/src/features/infill_zones.rs` (the feature),
`core/model/src/document/infill_zones.rs` (which zones count),
`core/model/src/print_files/infill_zones.rs` (the export),
`core/3mf/src/modifiers.rs` (the slicers' formats).

```json
{"cmd": "add_feature", "def": {"type": "infill_zones", "body": "F2.b0",
  "zones": [{"density": 40, "share": 0.25,
             "vertices": [[0, 0, 0], [10, 0, 0], [0, 10, 0], [0, 0, 10]],
             "triangles": [[0, 2, 1], [0, 1, 3], [0, 3, 2], [1, 2, 3]]}]}}
```

## Wood joints between placed members

Both paths are left out (empty) for bodies of the feature's own
component. The feature goes into a component that holds both
occurrences (the application puts it in the deepest one, the root for
members placed side by side there: `add_feature`'s `component`). It reads
each part in its component, moved into the feature's coordinates by the
placements on its path at the feature's point of the timeline, so the
joint is made where the design shows the members. What it makes of each
part (a grown end or tenon, a housing, groove, slot or mortise, the holes
of loose pieces, the pieces a cut splits off) is moved back into the
part's coordinates and stays in the part's component under the part's
ids; the members keep their components and placements, and nothing else
changes. Loose pieces (dowels, loose tenons, biscuits, splines, keys) are
bodies of the feature's component. An edit builds both members again,
and an undo takes the feature back in one step.

## Panelize

A feature that splits planar faces of a body off as panels of one
thickness, for cabinetry, with
`add_feature` and `edit_feature`, ordinary parameters, preview, Undo and
persistence. The definition is `core/model/src/features/panelize.rs`, what
the document adds (materials, components, names)
`core/model/src/document/panelize.rs`. It has no kernel family of its own:
each slab is the geometry kernel's extrusion of a body face
(`Kernel::extrude_face`) and booleans.

## Cell Grid

first in the model (`tools/ui-scripts/cell-grid-plate-timing.json`, run
by `mitcad-cli run --open <plate> --timings --answers <answers.json>`:
`Timing steps[i] preview cell_grid`, `add_feature`/`edit_feature`,
`recompute`; the previews' remarks in the answers), with the guards (size
1.7, about 3660 cells by the area: planned and refused with its count,
the plate left uncut; size 1.4, about 4330: refused before planning; two
squares of 10 whose box spans 198370 lattice positions planned and cut,
203280 refused), then through the panel in the application
(`tools/ui-scripts/cell-grid-plate-timing.mitcad-ui`, `MITCAD_LOG_TIMING=1`:
the `Timing worker` lines and `Recomputed <n> feature(s) in <t> ms`). The
outputs and `summary.txt` go to `build/cell-grid-timing/`, or to the
folder `CELL_GRID_TIMING_OUT` names. The numbers
are a release build's (`UI_APP=build/rel/app/mitcad
tools/cell-grid-timing.sh`): a debug build's model is several times
slower.

### Visibility and display > Sketches hidden while features use them

- **A sketch shown again hides with its next consumer.** A planar sketch
  that a feature uses and that its light bulb shows again
  (`set_feature_visible`, the Browser's eye) hides again when a command
  gives it another consumer that hides it: a feature that did not use the
  sketch before the command and does after it, such as an `add_feature`
  of an Extrude of another of its regions, or an `edit_feature` that makes
  a feature use it. The command forgets the light bulb in its own undo
  step, so undo brings back the feature and the shown sketch together and
  redo both. Only a new pair of sketch and consumer counts: an edit that
  keeps which features use which sketches (another distance, another
  region of the same sketch, a reorder), a recompute, a parameter change,
  a timeline marker move, a preview and a refused command leave the light
  bulb as it was. Hiding a sketch by hand is never undone so.

- **The preference** *Hide a sketch when a feature uses it* (Preferences ›
  Sketch: All features, the default; Non-construction features; None)
  says which consumers hide a sketch: All features any feature,
  Non-construction features a feature outside the Browser's Construction
  folder (a Helix Curve or Plane Along Path that starts to use a shown
  sketch keeps it shown;
  [Sketches shown for construction](sketch-geometry.md#sketches-shown-for-construction)),
  None none.
  - `Document::set_used_sketch_hiding(UsedSketchHiding::None)` sets it
    (runtime only: neither saved, undone nor recomputed;
    `Document::used_sketch_hiding`, `All` by default). The application's
    bridge holds the preference for the whole process
    (`set_used_sketch_hiding`, `core/ffi`) and sets it on the document
    before each `command`; a file's import (`import_f3d` and the others,
    as a command or in an array) runs with the default. The CLI, scripts
    and the headless MCP server keep the default.
  - With None, a command after which a planar sketch has its first
    consumer (`add_feature`, `edit_feature`, a reorder, a move into a
    component, any command that changes which features use it) sets its
    light bulb on (`visible: true`, `visible_set: true` in the `timeline`
    query) when the sketch was there and shown before the command, in the
    command's own undo step (`Add Extrude1`); undo takes it back with the
    feature. A sketch the command made, and one hidden before (by hand or
    as used already), follows the default and stays hidden. A shown
    sketch stays shown through every use.
  - Light bulbs already set or hidden do not change when the preference
    changes. The losing of the last consumer works the same with every
    choice: the light bulb is forgotten and the sketch is shown by
    default. A light bulb set so is saved like one set by hand
    (`"visible": true` on the sketch), so the design opens the same with
    either preference.

### Visibility and display > New content under hidden parents

A component that only hidden occurrences place cannot be seen, whatever
its own light bulb and its occurrence's say. A command that adds content
to such a component, `add_feature` (a new body), `create_component`,
`insert_component` (Insert Component, Insert from Library), `import_file`
and `paste_new`, shows those occurrences again as part of its own undo
step, so that what it added can be seen.

- The reply's `shown_parents` lists them: `occurrence` (uid), `name`
  (`Fairlead:1`) and `path` (the names from the root,
  `Fairlead:1/Post:1`). The application says it in the status bar
  ("Fairlead:1 was hidden; shown so the new component can be seen."; a
  new body for `add_feature`) and logs `Hidden parents shown: Fairlead:1
  (by insert_component)`.
