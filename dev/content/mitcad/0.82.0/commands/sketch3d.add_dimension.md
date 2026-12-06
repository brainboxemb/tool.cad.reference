{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "sketch3d.add_dimension",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/sketch3d.add_dimension.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/sketch3d.add_dimension.json)

3D sketches: \`spatial\_sketch\` and \`sketch3d\`

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/sketch3d.add_dimension.json)

## Native command JSON Schema

Adds a dimension, driving or driven. Result: made. Its reference: model\_reference \{"command": "sketch3d.add\_dimension"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.add_dimension" ` | Yes |  |  |
| ` dimension ` | ` object ` | Yes | What it measures, as in the definition without id and value |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` driven ` | ` boolean ` | No | Only measures (takes no value) | default: ` false ` |
| ` value ` | ` number \| string ` | No | Its value; left out: what it measures now: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` dimension `

- ` type ` — ` string ` (required in this object): enum: ` ["length", "offset", "radius", "diameter", "arc_length", "spline_length", "major_radius", "minor_radius", "angle", "tangent_magnitude", "offset_along"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.add_dimension",
    "dimension": {
      "line": "c3",
      "type": "length"
    },
    "sketch": "F1",
    "value": 40
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a dimension, driving or driven. Result: made. Its reference: model_reference {\"command\": \"sketch3d.add_dimension\"}.",
  "examples": [
    {
      "cmd": "sketch3d.add_dimension",
      "dimension": {
        "line": "c3",
        "type": "length"
      },
      "sketch": "F1",
      "value": 40
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.add_dimension"
    },
    "dimension": {
      "description": "What it measures, as in the definition without id and value",
      "properties": {
        "type": {
          "enum": [
            "length",
            "offset",
            "radius",
            "diameter",
            "arc_length",
            "spline_length",
            "major_radius",
            "minor_radius",
            "angle",
            "tangent_magnitude",
            "offset_along"
          ],
          "type": "string"
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    },
    "driven": {
      "default": false,
      "description": "Only measures (takes no value)",
      "type": "boolean"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "value": {
      "description": "Its value; left out: what it measures now: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "sketch",
    "dimension"
  ],
  "title": "sketch3d.add_dimension",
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
| `sketch3d.add_dimension` | `dimension`: as in the definition without `id` and `value`: `length` (`line`), `offset` (`a`, `b`: points, `axis`: the signed `b - a`), `radius`, `diameter`, `arc_length` (`curve`), `spline_length` (`curve`: driving or driven, mitcad#1661), `angle` (`a`, `b`: two lines, or a line and an arc or circle whose normal is the direction, or two normals; radians strictly between 0 and pi, a person's value in degrees; no intersection implied, mitcad#1661), `tangent_magnitude` (`curve`: an open spline, `end`: `start` or `end`; `abs(C'(t))` in its parameter, the stored tangent's length, mm; a fit-point spline's end must be free or held by a tangency or curvature continuity, mitcad#1661); `value` (default: what it measures now), `driven` (default false; a driven one takes no `value`; it gets a read-only reference parameter `d<n>` that the features after the sketch and the sketch's own driving dimensions may use, mitcad#1661) | `made` the dimension; a driving one's value is a parameter owned by the sketch, or the named parameter given |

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

**The drawing tools** of the application (mitcad#1525, app/COMMANDS.md
"3D sketch drawing tools") send these commands as an API client would:
a Line's typed Offsets as `offsets` (a field not typed `null`, a typed 0
kept as a driving 0), Axis and Length as `axis`, `sense` and `length`,
Keep Axis as `axis` and `sense`, Keep Plane as `normal_axis` and
`normal_sense`, a snap's source as `start_source`, `end_source` or
`source`; what a curve's command does not take follows it in the same
undo step, merged with `merge_undo` (`Add Line in 3DSketch1`): an
attachment of a spline point or an arc's centre (`sketch3d.attach`), a
relation of a new point with the sketch's own curve (`point_on`,
`midpoint`), an offset typed for an arc's or a spline's point
(`sketch3d.add_dimension` of type `offset` from the point before it).
No command is only the tools'. Tests: `core/model-tests/api/src/sketch3d_tests.rs`
(`the_drawing_tools_commands_make_one_step_each`: offsets with an
explicit zero, Axis and Length, a free end's two degrees of freedom, a
merged Point on Curve undone as one step, a spline point's offset, a
Center Point Arc with Keep Plane, radius and arc length) and CLI
`sketch3d_tools` (the same on the geometry kernel with a Midpoint snap of
a box edge that follows the box).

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

Dimensions: `angle`, `spline_length` (driving or driven) and
`tangent_magnitude`, as `sketch3d.add_dimension` above. The solve
measures a spline's length with the formula a driving one holds
(Gauss-Legendre quadrature of `abs(C')` on its knot spans), so a driving
length measures its value.
