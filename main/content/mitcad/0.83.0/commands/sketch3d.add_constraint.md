{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "sketch3d.add_constraint",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/sketch3d.add_constraint.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/sketch3d.add_constraint.json)

3D sketches: \`spatial\_sketch\` and \`sketch3d\`

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/sketch3d.add_constraint.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

3D sketches: `spatial_sketch` and `sketch3d`

| Command | Fields | Result |
|---|---|---|
| `sketch3d.add_constraint` | `constraint`: as in the definition without `id`: `coincident` (`a`, `b`: points), `fix` (`point`; `at` left out: where it is now), `attach` (`point`, `source`), `align` (`line`, `axis`, `sense`), `point_on` (`point`, `curve`: a line between its ends, an arc's full circle, a spline within its range), `midpoint` (`point`, `curve`: a line or an arc), `tangent` (`a`, `b`: curves, `at`: their shared point; `sense` left out: taken from the geometry and then kept), `equal` (two lines' lengths or two arcs' or circles' radii), `normal_align` (`curve`, `axis`, `sense`: an arc's or circle's free normal), `on_sketch_plane` (`points`: their elevation groups join the sketch's one On Sketch Plane relation), and `parallel`, `perpendicular`, `symmetric`, `concentric`, `curvature` and `on_plane` (see "3D relations and dimensions" below, mitcad#1661) | `made` the relation (the On Sketch Plane relation it joined); in-plane relations are a converted sketch's only and refused |

## 3D sketches: `spatial_sketch` and `sketch3d`

Curves: `line` (`start`, `end`), `arc` (`center`, `start`, `end`, `normal`,
`plane` {`axis`, `sense`} for a plane-bound one), `circle` (`center`,
`radius`, `normal`, `plane`), `spline` (`degree`, `control`, `weights`,
`knots`), `fitted_spline` (`points`, `closed`, `ends`, `tangents`: the
end tangents C'(t) [start, end] the last solve left at a free or tangent
end, null at another; the next solve starts from them, so a dragged
handle stays, mitcad#1526), and a converted
sketch's `ellipse`, `elliptical_arc` and `reference`; each with
`construction` when it is one. Relations as `sketch3d.add_constraint` takes
them, with `id` (and a Fix's `at`, a tangency's `sense`); a converted
sketch's `in_plane` and `in_plane_fixed`. Dimensions as
`sketch3d.add_dimension` takes them, with `id` and, when driving, `value`
(the parameter's name); a driven one with `reference` (its reference
parameter's name, mitcad#1661).

**Editing** in the application (mitcad#1526, app/COMMANDS.md "3D sketch
editing") sends these commands as an API client would: a relation or a
dimension added from the selection (`sketch3d.add_constraint`,
`sketch3d.add_dimension` without `value`: at what it measures; several
alignments merged into one step), `sketch3d.set_dimension` and
`sketch3d.set_driven` from the list, `sketch3d.remove` of a relation, a
dimension or the selection (`dependents` once the user takes them),
`sketch3d.fix`, `sketch3d.detach`, `sketch3d.attach` and
`sketch3d.replace_reference` with a source picked in the view, and
`sketch3d.drag` with `preview` while a point, a curve (its points by one
offset) or a tangent handle is dragged, without it on release. Tests:
`core/model-tests/api/src/sketch3d_tests.rs`
(`tangent_handles_curves_and_dimensions_are_edited`),
`core/model/src/spatial_sketch_tests.rs` (`a_dragged_tangent_handle_stays`)
and CLI `sketch3d_edit` (W2, W3 and W17 through the commands).

### 3D sketches: `spatial_sketch` and `sketch3d` > 3D relations and dimensions

`sketch3d.add_constraint` takes, besides the relations above:

| Relation | Fields | Rows and freedom |
|---|---|---|
| `parallel` | `a`, `b`: each a line (its direction from start to end) or an arc or circle (its normal) | parallel either way, with no intersection implied: two rows |
| `perpendicular` | `a`, `b` as `parallel` | at right angles, no intersection implied: one row |
| `symmetric` | `a`, `b` (points), `plane` | the points mirrored across the plane: their middle on it and the line between them along its normal (three rows) |
| `concentric` | `a`, `b` (arcs or circles), `normal` (default true) | one centre (three rows; none when they share the centre point) and, with `normal`, parallel planes (two rows); `"normal": false` keeps the centre only |
| `curvature` | `a`, `b` (a spline and a line, an arc or a spline), `at` (the point where the spline ends and they join), `sense` (as a tangency's) | curvature continuity (G2): the tangency's rows and equal curvature vectors across the tangent (two rows); the spline's end then is held as by a tangency (its tangent handle drags, a natural end's curvature rows go); a cubic through fit points takes the rest from its next fit points |
| `on_plane` | `points`, `plane` | each point on the plane (one row each; it slides on it) |

### 3D sketches: `spatial_sketch` and `sketch3d` > Linked references of 3D sketches

`sketch3d.add_point`'s `source`, `sketch3d.add_line`'s and
`sketch3d.add_arc`'s `start_source` and `end_source`, and an `attach`
relation of `sketch3d.add_constraint` take every source: a curve source
puts the point on the curve. `sketch3d.detach` removes a point's
attachment or its relations with reference curves, and a record nothing
uses any more goes with its last user (also when its last relation is
removed or its last point deleted). The `sketch3d` query lists the records
in `references`: [{`id` (`k3` or `c7`), `kind` (`point`, `curve`, or
`face` for an On Face relation, mitcad#1549),
`source`, `body`, `occurrence` (the link's source path), `mode` (`include`
or `project`), `users` (the attached point, or the relations with the
reference curve), `status` (`ok`, `failed` with its `message`, or `unknown`
when the last evaluation stopped before it)}].

### 3D sketches: `spatial_sketch` and `sketch3d` > Points on faces of 3D sketches

`sketch3d.add_point`'s `source`, `sketch3d.add_line`'s and
`sketch3d.add_arc`'s `start_source` and `end_source`, and an `on_face`
relation of `sketch3d.add_constraint` (`{"type": "on_face", "point":
"p3", "source": {...}}`) put a point on a face. `sketch3d.detach` removes
a point's On Face relations with its other links. The `sketch3d` query
lists each On Face relation in `constraints` and in `references` with
`kind` `face`, its `body`, `occurrence`, `users` (the point) and `status`.

### 3D sketches: `spatial_sketch` and `sketch3d` > Shapes and lines on a rotated plane of 3D sketches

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
