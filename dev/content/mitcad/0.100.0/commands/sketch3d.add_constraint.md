{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.add_constraint",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.add_constraint.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.add_constraint.json)

3D sketch commands \> Relations and dimensions of 3D sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.add_constraint.json)

## Native command JSON Schema

Adds a relation. Result: made. Its reference: model\_reference \{"command": "sketch3d.add\_constraint"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.add_constraint" ` | Yes |  |  |
| ` constraint ` | ` object ` | Yes | A relation as in the definition, without id: coincident, fix, attach, align, point\_on, midpoint, tangent, equal, normal\_align, on\_sketch\_plane, parallel, perpendicular, symmetric, concentric, curvature, on\_plane; model\_reference \{"command": "sketch3d.add\_constraint"\} gives their fields |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` constraint `

- ` type ` — ` string ` (required in this object)

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.add_constraint",
    "constraint": {
      "a": "p1",
      "b": "p4",
      "type": "coincident"
    },
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a relation. Result: made. Its reference: model_reference {\"command\": \"sketch3d.add_constraint\"}.",
  "examples": [
    {
      "cmd": "sketch3d.add_constraint",
      "constraint": {
        "a": "p1",
        "b": "p4",
        "type": "coincident"
      },
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.add_constraint"
    },
    "constraint": {
      "description": "A relation as in the definition, without id: coincident, fix, attach, align, point_on, midpoint, tangent, equal, normal_align, on_sketch_plane, parallel, perpendicular, symmetric, concentric, curvature, on_plane; model_reference {\"command\": \"sketch3d.add_constraint\"} gives their fields",
      "properties": {
        "type": {
          "type": "string"
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "constraint"
  ],
  "title": "sketch3d.add_constraint",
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

3D sketch commands > Relations and dimensions of 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.add_constraint` | `constraint`: as in the definition without `id`: `coincident` (`a`, `b`: points), `fix` (`point`; `at` left out: where it is now), `attach` (`point`, `source`), `on_face` (`point`, `source` a face), `align` (`line`, `axis`, `sense`), `point_on` (`point`, `curve`: a line between its ends, an arc's full circle, a spline within its range), `midpoint` (`point`, `curve`: a line or an arc), `tangent` (`a`, `b`: curves, `at`: their shared point; `sense` left out: taken from the geometry and then kept), `equal` (two lines' lengths or two arcs' or circles' radii), `normal_align` (`curve`, `axis`, `sense`: an arc's or circle's free normal), `on_sketch_plane` (`points`: their elevation groups join the sketch's one On Sketch Plane relation), the [3D relations](#3d-relations-and-dimensions) `parallel`, `perpendicular`, `symmetric`, `concentric`, `curvature` and `on_plane`, a rotated plane's `align_along` and `normal_along`, and the relations of control polygon segments `segment_align`, `segment_align_along`, `segment_parallel`, `segment_perpendicular`, `segment_equal` ([sketch-constraints.md](sketch-constraints.md), "Constraints on control polygon segments") | `made` the relation (the On Sketch Plane relation it joined); `in_plane` and `in_frame` relations are a converted sketch's and the shapes' only and refused; `Add Constraint` |

### Kinds of sketch constraints > Constraints on control polygon segments

- 3D relations (`sketch3d.add_constraint`): `segment_align` (`segment`,
  `axis` `x`, `y` or `z` of the sketch, `sense` `positive` or
  `negative`), `segment_align_along` (`segment`, `direction` in the
  sketch's coordinates, `sense`), `segment_parallel`,
  `segment_perpendicular` (`segment`, `to`: a line, an arc's or circle's
  normal, or another segment), `segment_equal` (`segment`, `to`: a line
  or another segment). 3D dimensions (`sketch3d.add_dimension`):
  `segment_length` (`segment`) and `segment_angle` (`segment`, `to` as
  for Parallel).

#### Feature definitions > spatial_sketch > Curves, relations and dimensions of a 3D sketch

- Relations as [`sketch3d.add_constraint`](#relations-and-dimensions-of-3d-sketches)
  takes them, with `id` (and a Fix's `at`, a tangency's `sense`); the shapes'
  `in_plane`, `in_frame`, `plane_bound` and `frame_bound` relations; a
  converted sketch's `in_plane` and `in_plane_fixed`.

#### 3D sketch commands > Drawing in a 3D sketch > Shapes and lines on a rotated plane

`in_frame` relations come with the shapes only (`sketch3d.add_constraint`
refuses them, as `in_plane`); the others can be added to any sketch. A
sketch with them turns back into 2D only where its geometry lies in the
sketch plane: they go with it as another frame plane's do, a tilted
ellipse, a text on a rotated plane and a circle's normal held across the
sketch's normal are named. Tests:
`core/model-tests/api/src/sketch3d_tests.rs`
(`shapes_on_a_rotated_plane_are_solved_saved_and_read_again`: a circle, a
rectangle, an ellipse, a polygon, a text and lines along the frame's axes
solved, saved and read again).

### 3D sketch commands > Linked references of 3D sketches

`sketch3d.add_point`'s `source`, `sketch3d.add_line`'s and
`sketch3d.add_arc`'s `start_source` and `end_source`, an `attach` relation
of `sketch3d.add_constraint` and an `on_face` relation (`{"type":
"on_face", "point": "p3", "source": {...}}`) take every source: a curve
source puts the point on the curve, a face on the face. A record nothing
uses any more goes with its last user (also when its last relation is
removed or its last point deleted).

#### 3D sketch commands > Editing 3D sketches > Editing in the application

Editing in the application (app/COMMANDS.md "3D sketch editing") sends
these commands as an API client would: a relation or a dimension added
from the selection (`sketch3d.add_constraint`, `sketch3d.add_dimension`
without `value`: at what it measures; several alignments merged into one
step), `sketch3d.set_dimension` and `sketch3d.set_driven` from the list,
`sketch3d.remove` of a relation, a dimension or the selection
(`dependents` once the user takes them), `sketch3d.fix`,
`sketch3d.detach`, `sketch3d.attach` and `sketch3d.replace_reference` with
a source picked in the view, and `sketch3d.drag` with `preview` while a
point, a curve (its points by one offset) or a tangent handle is dragged,
without it on release. Tests: `core/model-tests/api/src/sketch3d_tests.rs`
(`tangent_handles_curves_and_dimensions_are_edited`),
`core/model/src/spatial_sketch_tests.rs` (`a_dragged_tangent_handle_stays`)
and CLI `sketch3d_edit` (W2, W3 and W17 through the commands).
