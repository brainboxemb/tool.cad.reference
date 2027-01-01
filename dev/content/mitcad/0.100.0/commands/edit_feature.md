{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_feature",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_feature.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_feature.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_feature.json)

## Native command JSON Schema

Replaces a feature's definition (the same type) and recomputes. Result: parameters created. Its reference: model\_reference \{"command": "edit\_feature"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_feature" ` | Yes |  |  |
| ` def ` | ` object ` | Yes | A feature definition: its type and that type's fields. model\_reference \{"feature": "\<type\>"\} gives a type's fields and an example definition. |  |
| ` uid ` | ` string ` | Yes | The feature (F\<number\>; a name is refused) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` display_offset ` | ` array \| null ` | No | A construction plane's drawing moved from where it is fitted, mm along the plane's x and y axes, in the same undo step; null puts it back, left out keeps it | minItems: ` 2 `; maxItems: ` 2 ` |
| ` display_size ` | ` number \| array \| null ` | No | A construction plane's square side (or \[width, height\]) or axis's length as drawn, mm, set in the same undo step; null clears it (drawn fitted), left out keeps it | maximum: ` 1000000 `; exclusiveMinimum: ` 0 `; minItems: ` 2 `; maxItems: ` 2 ` |
| ` follow_kind ` | ` boolean ` | No | A joint or motion link whose type the edit changes is renamed after its new type (Revolute1 becomes Rigid1) while its name is automatic, in the same undo step; a name the user gave stays | default: ` false ` |
| ` name ` | ` string ` | No | The feature's name from now on, set in the same undo step; left out keeps it | minLength: ` 1 ` |
| ` screen_size ` | ` boolean ` | No | Keep Screen Size of a construction plane or axis (drawn at a size on the screen whatever the zoom), set in the same undo step; left out keeps it |  |


### Structure: ` def `

- ` type ` — ` string ` (required in this object): The feature type; enum: ` ["sketch", "extrude", "fillet", "chamfer", "shell", "draft", "offset_face", "delete_face", "replace_face", "split_body", "split_face", "construction_plane", "construction_axis", "construction_point", "base", "revolve", "hole", "thread", "rectangular_pattern", "circular_pattern", "path_pattern", "mirror", "combine", "move", "align", "scale", "box", "cylinder", "sphere", "torus", "sweep", "loft", "pipe", "coil", "rib", "web", "component_from_bodies", "move_occurrence", "capture_position", "helix", "joint", "as_built_joint", "joint_origin", "rigid_group", "constraint_set", "placeholder", "pattern_at_points", "sheet_rules", "sheet_face", "sheet_flange", "sheet_bend", "sheet_fold", "sheet_corner_round", "sheet_corner_chamfer", "sheet_unfold", "sheet_refold", "sheet_cut", "remove_body", "sheet_corner_relief", "derive", "derived_part", "bound_length", "sheet_contour", "sheet_perforate", "sheet_convert", "motion_link", "emboss", "bounding_solid", "boundary_fill", "mesh_convert", "patch", "stitch", "thicken", "offset_surface", "ruled_surface", "extend_surface", "trim_surface", "untrim_surface", "unstitch", "reverse_normal", "blend_surface", "boundary_surface", "match_surface", "fair_surface", "plastic_rule", "boss", "lip", "groove", "snap_fit", "rest", "body_transfer", "gear", "move_face", "scale_pattern", "pulley", "printable_bearing", "dogbone", "mortise_tenon", "envelope", "intersection_curve", "spatial_sketch", "flex", "coordinate_system", "helix_curve", "form", "edge_frame", "fill_cavity", "press_pull", "finger_joint", "t_nut_slot", "flat_pack", "panelize", "mesh_decimate", "mesh_repair", "mesh_remove", "mesh_segment", "mesh_fit_surface", "cell_grid", "cone", "end_cap", "isoparametric_curve", "sheet_lofted_flange", "mesh_smooth", "mesh_combine", "mesh_offset", "mesh_align", "mesh_plane_cut", "wood_joint", "sheet_bead", "split_for_bed", "table_pattern", "shaft_spline", "midsurface", "weld", "kerf_cuts", "blend_curve", "sheet_contour_roll", "sheet_extend", "sheet_punch", "sheet_contour_flange", "sheet_corner_seam", "sheet_rip", "keep_pieces", "reference_faces", "reference_edges", "equation_curve", "router_edge", "curve_on_face", "offset_curve", "pocket_insert", "composite_curve", "print_regions", "curve_through_points", "measured_parameter", "knurl", "support_regions", "wrap_body", "tube", "thread_conversion", "sheet_bump_bend", "shaft_groove", "flatten", "infill_zones", "sheet_swept_flange", "wing", "bend_board", "flatten_board", "bend_again", "rebuild_surface", "silhouette_curve", "living_hinge", "sheet_jog", "wing_structure", "propeller", "linear_dimension", "radial_dimension", "frame_plate", "plate_cut", "cope", "fan", "rounding_radius", "remove_component"] `

### Structure: ` display_offset `

- ` Array item ` — ` number `

### Structure: ` display_size `

- ` Array item ` — ` number `: maximum: ` 1000000 `; exclusiveMinimum: ` 0 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_feature",
    "def": {
      "extent": {
        "distance": "h",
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
    "uid": "F2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Replaces a feature's definition (the same type) and recomputes. Result: parameters created. Its reference: model_reference {\"command\": \"edit_feature\"}.",
  "examples": [
    {
      "cmd": "edit_feature",
      "def": {
        "extent": {
          "distance": "h",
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
      "uid": "F2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "edit_feature"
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
      "description": "A construction plane's drawing moved from where it is fitted, mm along the plane's x and y axes, in the same undo step; null puts it back, left out keeps it",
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
      "description": "A construction plane's square side (or [width, height]) or axis's length as drawn, mm, set in the same undo step; null clears it (drawn fitted), left out keeps it",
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
    "follow_kind": {
      "default": false,
      "description": "A joint or motion link whose type the edit changes is renamed after its new type (Revolute1 becomes Rigid1) while its name is automatic, in the same undo step; a name the user gave stays",
      "type": "boolean"
    },
    "name": {
      "description": "The feature's name from now on, set in the same undo step; left out keeps it",
      "minLength": 1,
      "type": "string"
    },
    "screen_size": {
      "description": "Keep Screen Size of a construction plane or axis (drawn at a size on the screen whatever the zoom), set in the same undo step; left out keeps it",
      "type": "boolean"
    },
    "uid": {
      "description": "The feature (F<number>; a name is refused)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid",
    "def"
  ],
  "title": "edit_feature",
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
| `edit_feature` | `uid`, `def` (same type); `display_size`, `display_offset` (optional, as for `add_feature`: null clears it, left out keeps it; refused before the feature changes) and `screen_size` (optional: left out keeps it); `name` (optional: the feature's name from now on, set in the same undo step; an empty one is refused before the feature changes) | `parameters` (created); `user_parameters` and `notes` when a value that uses its slot's own parameter kept that parameter as a user parameter ([Values](#values)); `areas` as for `add_feature`; when the edit makes a new component placed beside a component that takes no components `placed_in`, `instead_of`, `placement_warning` ([Design policy](#design-policy)); one undo step, the edit's label (`Resize Plane1` when only the display size changes) |

## Values

- **A feature value that uses the slot's own parameter**
  follows the same rule in `edit_feature`: `depth * 2` in the distance of
  an extrusion whose distance is `depth` (its own parameter) keeps `depth`,
  with its name, expression and value, as a user parameter, and the
  distance takes the value as a new parameter of the extrusion (the next
  free `d<n>`; `height = depth * 2` names it `height`), in the same command
  and undo step. Unlike a sketch dimension's, the bare own name (`depth`)
  leaves the slot as it is: definitions read back from the model (the
  `feature` query's `def`) name their own parameters so. A parameter
  another slot of the feature or another feature uses as well stays the
  feature's: the slot only gets a parameter of its own. The result's
  `user_parameters` lists what moved (`name`, `slot` such as
  `extent.distance`, and the `parameter` the slot uses now) and its `notes`
  say it (`depth is now a user parameter (10 mm); Extrude1 distance is d3
  = depth * 2`); a preview of the edit says it in its `infos` and moves
  nothing. `depth = depth * 2` is a circular reference, as above. To move
  a feature's own parameter as it is, use `move_to_user_parameters`
  ([Move to User Parameters](parameters.md#move-to-user-parameters)).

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

## Features that follow an operation change

An `edit_feature` that changes a feature's operation between modifying
bodies (Join, Cut, Intersect) and making them (New Body, New Bodies, New
Component, New Components), or between two of those that make them, takes
along the later features that
work only on the geometry the feature makes: a fillet on the extrude's
edges, a fillet on that fillet's faces, a sketch on one of its faces.

## Failed features in command results

- `edited`: the command added the feature or edited it: its definition,
  suppression or component changed, or it is the `uid` of
  `edit_feature`, `suppress_feature` or `reorder_feature` or the `sketch`
  of a sketch command (an edit of a dimension's value changes no
  definition);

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

## Scripts

A step `{"preview": {"cmd": "add_feature", "def": {…}}}` (or an
`edit_feature` command; a step with no `cmd` whose `preview`
is an object, so a command's own `"preview": true`, as `sketch3d.drag`
takes it, stays the command's) evaluates the command as a command
panel's [preview](#preview) does, committing nothing; the same command
sent next commits what the preview computed. A preview whose `status` is
not `ok` fails the script, unless the step has `"error_contains"` beside
`preview`: then the preview must fail, its `status`
`error` and its `error` containing that text (a panel that refuses
what it is given, before its OK).
With `"result"` beside `preview` its report must contain that value, as a
`"query"` expectation's answer does (`cli.cut_preview_removed`).
With `mitcad-cli run --timings` its line is
`Timing steps[5] preview sheet_flange: 12.40 ms`, so a script times a
panel's previews and its OK apart.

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

- `uid`: an existing feature instead of a new one. `name` is then the name
  it takes when its own is taken away: its own when that is a default name
  already (`Extrude1` stays `Extrude1`), else the next one, itself not
  counted; for sheet rules that still come from a library, one after the
  library's rules. `after_edit` is the name it has after `edit_feature` with this
  `def` and no `name`: its own, or with `follow_kind` the one after its new
  type while its name is automatic.

`edit_feature` with **`name`** renames the feature in the edit's undo step
(`Edit Base plate`), also when the definition stays as it was; a name given
wins over `follow_kind`. The rules are `rename_feature`'s ([Feature names
are not unique](#feature-names-are-not-unique)).

### Parameter commands and queries > Move to User Parameters

Moves any model parameter, a feature's or a sketch dimension's, to the
user parameters as it is. A sketch dimension's own parameter also moves
with `sketch.set_dimension` and its bare name; a feature's value has only
this command (`edit_feature` with the bare own name leaves the slot as it
is; [Values](core.md#values)).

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

#### Feature definitions > reference_faces, reference_edges > Linked and detached references

The link is changed by two commands, each one undo step (`Detach <name>`,
`Link <name>`):

| Command | Fields | Result |
| --- | --- | --- |
| `detach_reference` | `feature`: a linked `reference_faces` or `reference_edges` that built at the marker | `feature`, `linked` (false), `status`. Refused in words: another feature (`only a reference of faces or edges is detached`), a detached reference (`the reference is detached already`) and one without a result at the marker (`the reference has no shape to keep: it must build at the timeline marker`) |
| `link_reference` | `feature`: a detached `reference_faces` or `reference_edges` | `feature`, `linked` (true), `status`; the kept shape is dropped and the linked curves are named as they were. Refused in words: another feature (`only a reference of faces or edges is linked to its sources`), a linked reference (`the reference is linked to its sources already`) and a link that would fail (`the reference cannot be linked to its sources: ` with the reason the feature would give); the reference then stays detached. An `edit_feature` with new sources and no `detached` links it to them |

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

### Feature definitions > equation_curve

| Field | Takes | Default |
|---|---|---|
| `x`, `y`, `z` | formulas of `t` and the parameters (a text; a number is kept as its text) | required |
| `start`, `end` | the range of `t`: expressions of the parameters, `end` beyond `start` | required |
| `variable_unit` | what `t` is: `none` (a plain number), `angle` or `length` | `none` (left out) |
| `frame` | a plane with its axes: an origin plane (`"xy"`), a construction plane or a Coordinate System (its uid), a planar face (`{"body", "face"}`) | the component's origin and axes (left out) |
| `tolerance` | how far the curve may be from its formulas, mm, from 1e-6 to 10 | 0.01 (left out) |
| `expression_units` | the default units the formulas and the range are read in instead of the design's, `{"length": "mm", "angle": "deg"}`: what a curve copied from another design keeps ([Equation curves in a sketch](sketch-geometry.md#equation-curves-in-a-sketch), "Units of its own"); `edit_feature` with a definition without them reads the curve in the design's units | the design's (left out) |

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

```json
{"cmd": "edit_feature", "uid": "F4", "auto_operation": true,
 "def": {"type": "extrude", "profiles": [...], "extent": {"type": "distance", "distance": -5},
         "operation": "join"}}
```

The model evaluates the extrusion as a new body first (its tool does not
depend on the operation, and a Cut that reaches nothing makes none), tries
the tool against the visible bodies of the feature's owning component, and
then evaluates `def` as it is; the report is `def`'s, with

The suggestion is optional report data: the application decides whether to
follow it, and the stored definition is always the one explicitly
committed. The application asks it only for a new extrusion: while it
follows the suggestion, and, after the user chose the operation, with the
preview of a direction flip, whose failure then tries the suggested
operation. Press Pull on a profile, whose panel has no Operation row, asks
it with every preview and takes the answer. An edited extrusion keeps its
stored operation, so the
application sends no `auto_operation` with an `edit_feature`; the model
still answers one that does (`app/COMMANDS.md`, *Extrude*).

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

#### Feature definitions > Patterns > Copies of a grid named by their cells

- `cell_names` (bool, default false): asked for by the pattern's
  definition; an `edit_feature` that leaves it out keeps it. Without it
  copies are named by element number. Bodies' ids (`<pattern>.b<k>`),
  `suppressed_elements` and `skipped_copies` stay by element number.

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

## Edges circular copies leave alone

A `circular_pattern` of features may name, for single copies, edges the
patterned fillets and chamfers do not round there (`unrounded_edges`).
F4 is a fin, F5 its fillet; the first copy keeps one edge:

- An edit (`edit_feature`) that leaves the list out keeps it; the Circular
  Pattern panel, which has no input for it, edits so. An empty list takes
  it away.

### Wing: a solid panel from two airfoils > A wing of several sections

**Editing the sections.** `edit_wing_sections` changes the list in one undo
step and keeps the formulas, parameters and names of what it does not touch.
Send a whole new list with `edit_feature` only to set values.

The answer has `section`, the one to go on with (the new one of `add`,
`insert`, `split` and `duplicate`, the neighbor of a removed one, else the one
edited), and `parameters`, `user_parameters`, `notes` and `warnings` as
`edit_feature` has them. An edit that the wing cannot have (the last section
removed, a split at 0 %, a field the edit does not take) is refused in words,
and the design stays as it was.

### Wing Structure: ribs and spars > Overrides of single ribs

```json
{"cmd": "edit_feature", "uid": "F2", "def": {"type": "wing_structure", "source": "F1",
 "ribs": [{"id": "r1", "distribution": {"type": "count", "count": 7}, "thickness": 2}],
 "overrides": [{"rib": "r1:p1.3", "thickness": 4,
                "cutouts": [{"spar": "s1", "type": "slot_above"}]}],
 "spars": [{"id": "s1", "section": {"type": "rod", "diameter": 6},
            "start": {"panel": "p1", "at_ratio": 0, "chord_ratio": 0.3},
            "end": {"panel": "p1", "at_ratio": 1, "chord_ratio": 0.3}}]}}
```

## To Object in older designs

`direction_by_offset` (optional, `true` or left out): the extrusion goes the
older way. A design saved before 0.97 gets it on every such extrusion with an
`offset` when it is opened, so that its geometry stays as it was. It stays
through edits that leave it out, saves, copies and scripts; `false` in an
`edit_feature` takes it off. With it `flip` turns an extrusion whose offset is
longer than the way back: the one above then ends at z = 31.

## New Bodies and New Components

**Answers.** `add_feature`, `edit_feature` and `preview` list the areas in
`areas`, one row each: `area` (its number), `profiles` (`sketch`,
`region`), `curves` (`sketch`, `curve`) or `edges` (`body`, `edge`),
`bodies` (uids; none for an area the sketch has no more), and with
`new_components` `component` and `occurrence`. The `timeline` query lists
the components in `made_components`.

### Propeller: a hub and equal blades > Station commands

Each is one undo step, and the other stations keep their ids, names and
parameters. `edit_feature` with the whole definition does the same, matched
by the stations' ids.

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

## Closed paths in older designs

`older_start` (optional, `true` or left out): such a side is two faces. A
design saved before 0.97 gets it on every solid sweep when it is opened, so
that later features find the faces and edges they name. It stays through edits
that leave it out, saves, copies and scripts; `false` in an `edit_feature`
takes it off, and what names one of the two faces may then find another part
of the side or nothing. It changes nothing on an open path, or with the
`parallel` orientation, twist, taper, an end scale, guide rails or guide
surfaces.

#### Feature definitions > chamfer > The vertex form

A `chamfer` with `vertices` cuts corners off a body: each corner by the
triangle through the points at its distances along its three edges from
the vertex, the rest of those edges left straight and sharp. It is a form
of its own, next to the edge form:

- The form: `body` and `vertices`, a list of at least one corner, each
  vertex once. A corner has `vertex` and exactly one of `distance` (Equal
  Distance: the same distance along each of its three edges) and
  `distances` (Three Distances: each of the vertex's three edges by name
  with its `distance`, each edge once). The form has no `edges`, `sets`,
  `size`, `flip`, `reference_face`, `faces`, `all_edges`, `corner` or
  `setbacks`; a definition with any of them, with neither or both of
  `distance` and `distances`, with another key, or with an empty
  `vertices` is refused. A chamfer keeps its form: an `edit_feature` that
  would make an edge chamfer a vertex chamfer, or the other way round, is
  refused (`a chamfer keeps its type: …`). A refused command changes
  nothing.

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

## Fillet edges only where the body has them

A set of a [`fillet`](#fillet) takes `optional_edges`, a list of edge
names beside its `edges` and `faces`:

- An edit (`edit_feature`) that leaves `optional_edges` out keeps those of
  the old sets that share an edge with the new one, but for edges the
  fillet now names itself; the Fillet panel, which has no input for them,
  edits so. An empty list takes them away.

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

### Gear Drive > Edit in place

The first gear's `drive` record keeps each made feature's role (`roles`:
`Sun`, `Planet 2`, `Pin 1`, `Sun Joint`, `Planet 1 Mesh`, `Housing Bore
2`, …; a record without roles has its features' names, a bevel pair's
two moves `Bevel Gear 1` and `Bevel Gear 2` by their order).
`edit_gear_drive` builds the drive again from the new definition, but
each step whose role the drive made before (a feature of the same type in
the same component) edits that feature (`edit_feature`) instead of adding
one: the gears, the carrier, the pins, the housing's features, the joints
(their kind and origins; their driven values are kept, below) and the
links (their couplings) keep their ids, the members their components,
occurrences and names, so features built on a member (a hole in a gear, a
sketch on its face, a joint to it) follow the change. A bevel pair keeps
its two moves. Steps of new roles (a fourth planet, a housing turned on)
are added; the features of roles the new definition does not make (the
fourth planet again, a housing turned off, another type's members) are
deleted afterwards, the latest first, and the edit is refused in words
when another feature uses one (`the changed drive leaves out a part that
other features use: …`). The contact set is made again. One undo step,
`Edit Gear Drive`.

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

`flange_corner_relief`: `add_feature` and `edit_feature` of `sheet_rules` set
it to true unless the definition gives `false`. Rules saved without it keep
their flange corners without that relief until the rules are edited. A Flange
cuts the rules' corner relief at its corners with other bends only while it is
true, and only when the rules' process is metal (or left out); the relief
follows rule edits on recompute ([`sheet_corner_relief`](#sheet_corner_relief)).
Imported designs set it to false and keep the file's corners. The walls of a
flange on several edges still meet by their miters and corner gaps.

#### Feature definitions > sheet_face > Face: rules of its own

In `add_feature` and its `preview`, a `sheet_face` whose `rules` is a rules
definition (`type` `sheet_rules` may be left out) adds a `sheet_rules` feature
just before the Face and the Face using it: one undo step named after the Face
(`Add SheetFace1`), one recompute, the Face's `uid` and `name` and the rules'
`rules` uid in the answer. The preview evaluates both on a copy and reports the
Face. A saved Face always refers to its rules by uid; `edit_feature` takes no
inline rules (editing the rules is editing their feature, which every Face
using them follows).

#### Feature definitions > sheet_flange > Flange: a straight run and the reliefs at the edge's ends

`edit_feature` takes the definition as given: an edit that leaves out `run`
or `relieve_ends` removes it. The Flange and Hem panels, which do not show
them, send them back as they were loaded, `run` only where it is not refused
(`tools/ui-sheet-flange-loaded-ends-test.sh`).

#### Feature definitions > sheet_flange > Flange: sizes in the view

The `preview` (and `edit_feature`'s) of a `sheet_flange` lists
`flange_sizes`: where the Flange panel draws each of its sizes as a
dimension in the view, named by the panel's input. Points and directions
are `[x, y, z]` (mm, unit vectors; the flange's component's coordinates),
each size drawn by the value the panel shows, so that the dimensions follow
the panel without a new query. On one edge:

- `angle`: `{origin, axis, reference}`, a ring on the bend's axis at the
  middle of the bend; the definition's `angle` turns `reference` (the
  panel's flat continuation across the edge, or the Angle From plane's)
  right-handed about `axis` (the edge's canonical direction) onto the
  wall's direction (`FlangeSizes::shown_angle`).

- `length`: `{origin, direction}` along the wall's side at the bend's start
  end: from where `length.mode` measures (the tangent line, the inner or
  outer virtual sharp, the plane touching the bend's outer surface; along
  the inner surface for `tangent` and `inner`, the outer one for `outer`
  and `outer_tangent`) to the wall's end. Only for one bend with its wall
  (no hem, profile or cross-section).

- `start`, `end` (with `offsets`): along the edge, from its start and its
  end towards the flange.

- `relief_width`, `relief_depth`: the bend relief beside the flange's
  start (else its end), the definition's own or the rules': its width
  across it on the bend's start line, away from the bend's end; its depth
  along its middle from the bend's start line on the face (the stationary
  tangent, where `position` puts it) into the panel to the relief's tip. A
  Round relief's half circle lies inside the depth: its center is half the
  width short of the tip. A Tear relief (`slit`) has neither.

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

### Feature definitions > sheet_contour_flange

  ```json
  {"cmd": "edit_feature","uid":"F13","def":{"type":"sheet_contour_flange",
   "body":"F3.b0","boundary":{...},"sketch":"F7","curves":["c9","c11"],
   "extent":{"type":"offsets","start":35,"end":50},
   "relief":{"type":"slit","width":0,"depth":0}}}
  ```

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

### Feature definitions > flat_pack

A Flat Pack is edited as any feature (`edit_feature`): its plates are made
again, and its cut sheet keeps its parts.

### Insert Sheet Parts > The Sheet Rules Library

A design never reads a library to rebuild. `declined` in an origin is the
newer version the design kept its own values over. An `edit_feature` that
changes a value takes the origin away; one that changes none, whether it
names the origin or not, keeps it.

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

### Assembly datums and patterns > Release a copy from its pattern

One copy of a Rectangular, Circular or Path Pattern, a Mirror or a Pattern
at Points of components becomes an ordinary occurrence where it is
placed (`Document::release_pattern_copy`,
`core/model-commands/src/document/assembly_policy.rs`):

- **Editing the pattern.** An `edit_feature` whose definition leaves out
  `released` (or gives it empty) keeps the list (the edit panels never
  send it); one that gives entries replaces it.

### Pocket Insert > Pocket Insert definition: pocket_insert

`add_feature`, `edit_feature` and their previews take a `pocket_insert`
definition. The feature seats the picked part occurrence with a rigid
joint, cuts its pocket into the target and opens a sideways insertion
slot. All three are computed as one timeline feature and undo step.

## Joints

Joints connect occurrences and say how they may move against each other.
They are timeline features of the component they are added in (the active
one, or `component`), recomputed in order like `move_occurrence` and
`capture_position`, and edited, suppressed, reordered and deleted like
other features (`edit_feature` takes the `def` the `feature` query gives).
Joint features recompute nothing of the bodies and are never written to
the result store. They are saved as features (design file round trip);
files without them have none.

#### Joints > Joint features > Joint feature: joint

- **`x_offset`, `y_offset`.** Lengths, [values](core.md#values) (numbers,
  parameters or expressions; slots `x_offset` and `y_offset`, parameters
  in the parameters table like `offset`'s). Each is written to the design
  file only when given, and `edit_feature` changes them as any value; a
  joint without them has both at 0. They move origin `a` across the
  joint's z, so that two rails joined at their edges, each origin at its
  edge's middle, lie flush across the edge as well as along it. The
  joints the `.f3d` and other imports and BUILD make have offsets 0;
  `as_built_joint` and `joint_origin` have no X or Y offset.

### Rigid groups > Rigid group command

- **Recorded.** `add_rigid_group`, `add_feature`, `add_feature_at`,
  `edit_feature`, `edit_features` and their previews give a
  `rigid_group` without `relative` its members' placements at the marker.
  An edit that keeps the same members in the same order keeps the record
  the group has; a definition that gives `relative` keeps it (one per
  member after the first, rigid, or the feature fails). Imported groups
  are added the same way.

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

## Joints named after their type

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

```json
{"cmd": "add_joint", "kind": "revolute", "a": {"occurrence": "Arm:1", "geometry": "z"},
 "b": {"geometry": "z"}, "name_by_kind": true}
→ {"uid": "F12", "name": "Revolute1", …}
{"cmd": "edit_feature", "uid": "F12", "def": {"type": "joint", "kind": "rigid", …},
 "follow_kind": true}
```

Without the fields every name is as before: the CLI, scripts and saved
designs keep `Joint<n>` and `MotionLink<n>`. The application sends them
from Preferences › Assembly (app/COMMANDS.md, "Joints named after their
type"). A joint BUILD placed a part with keeps BUILD's
name `<part> on <target>`: a new BUILD joint named `Joint<n>` or by its
kind takes it, and a kind edit with `follow_kind` does not rename it.

## Picks on a linked body whose id changed

A joint on such geometry has an error that says to pick it again: `the edge
it uses was not found when the linked design of Board was read again: pick
the edge again`, or, when its body is not there, `the body it uses is no
longer in the linked design of Board: another body may have its geometry now,
so pick the geometry again`. Neither says that the geometry was deleted. The
ids are in the error's detail. `edit_feature` with another `geometry` in the
broken origin repairs the joint; everything else of it and its dependents
stay.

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

## Preserve parametric history

- **A pick that is not in the design** is written as the face or edge it
  will be once the failed feature builds, where that can be told (the face
  a rounding or bevel makes, or a face the feature made on the stored
  bodies). Else it is a name that no geometry has: the feature fails, says
  that the input is missing, and takes no face or edge near it. `edit_feature`
  gives it another.

- **Repair** with `edit_feature` or `set_parameter`: the features that
  depend on the repaired one are evaluated with it. The import is one undo
  step as always.

## Kerf Cuts: `kerf_cuts`

| Query | Fields | Result |
|---|---|---|
| `kerf_cuts` | `uid` (a Kerf Cuts feature), or `preview: true` for the previewed `add_feature` or `edit_feature` | `uid`, `name`, `status` and `error` (not with `preview`), and from the last evaluation, also of one whose cut failed after the layout: `count`, `kerf_width` (at the face), `included_angle_deg`, `per_side_deg`, `spacing` and `wood_between` (null for one kerf), `centers` (from the end), `gap_at_target` (how open each kerf still is at the target), `outside_radius`, `inside_radius`, `angle_deg`, `arc_length`, `thickness`, `depth`, `board_length` and `warnings`. Refused: `preview` with no Kerf Cuts being previewed (`no Kerf Cuts feature is being previewed`), a `uid` that is no Kerf Cuts (`F2 is not a Kerf Cuts feature`) |

## Bend Board: `bend_board`

| Query | Fields | Result |
|---|---|---|
| `bend_board` | `uid` (a Bend Board feature), or `preview: true` for the previewed `add_feature` or `edit_feature` | `uid`, `name`, `status`, `fixed` and `error` (not with `preview`), and from the last evaluation `bends`, `hinges` and `axis`, below. Refused: `preview` with no Bend Board being previewed (`no Bend Board feature is being previewed`) |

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

### BUILD: profile assemblies > Joint conditions

How profiles along sketch lines meet (code
`core/model-build/src/conditions.rs`), kept with each joint and changed
afterwards in one undo step for both members:

- **Kept**: each end's condition is its edge frame's `start_meets` or
  `end_meets` (*edge_frame*, below): the other member's sketch line and
  both sections across their lines. The edge frame works the end out
  from the lines at every recompute, so an end follows when the member
  it meets moves with its line, and each member keeps following its own
  line (its edge frame's offset, not a detached length). A member edited
  with `build_edit` (any edit but `joint` and `shared_mitre`: `along`,
  `rotate`, `flip`, and a size swap by `config` or `parameters` among
  them) gets its sections kept anew in the joints it is in, the others'
  included, in the edit's undo step: a T's stem at the
  near side of a member swapped to a wider size stops at its new near
  side, and one undo takes both back. Editing the derived part with
  `edit_feature` also refreshes the stored sections in the same undo
  step, and so does an edit of the sketch a member's section is a region
  of (*A sketch's region as a profile's section*). If an edit elsewhere
  leaves a stored section out of date, `build_end_meets` describes it in
  `joint.warning`.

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

## The source of a Build part

A placed part is made by its derived part, whose `source` says from what;
the record's `source`, and so `build_parts`, the cut list and the parts
list, is always that one. `edit_feature` that gives the derived part another
`source` changes the record in the same undo step, and answers a warning:
the lists are right, but the joints, the lengths and what is placed on the
part stay as they were for the old section, which `build_edit` with `part`
carries over. A source the design does not have is refused. A design saved
with the two apart lists right when it is opened.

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
