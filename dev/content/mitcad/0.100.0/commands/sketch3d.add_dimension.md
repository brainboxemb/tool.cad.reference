{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.add_dimension",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.add_dimension.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.add_dimension.json)

3D sketch commands \> Relations and dimensions of 3D sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.add_dimension.json)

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

- ` type ` — ` string ` (required in this object): enum: ` ["length", "offset", "radius", "diameter", "arc_length", "spline_length", "major_radius", "minor_radius", "angle", "tangent_magnitude", "offset_along", "segment_length", "segment_angle", "extension"] `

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
            "offset_along",
            "segment_length",
            "segment_angle",
            "extension"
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
| `sketch3d.add_dimension` | `dimension`: as in the definition without `id` and `value`: `length` (`line`), `offset` (`a`, `b`: points, `axis`: the signed `b - a`), `offset_along` (`a`, `b`, `direction`), `radius`, `diameter`, `arc_length` (`curve`), `major_radius`, `minor_radius` (`curve`: an ellipse), `spline_length` (`curve`: driving or driven), `angle` (`a`, `b`: two lines, or a line and an arc or circle whose normal is the direction, or two normals; radians strictly between 0 and pi, a person's value in degrees; no intersection implied), `tangent_magnitude` (`curve`: an open spline, `end`: `start` or `end`; `abs(C'(t))` in its parameter, the stored tangent's length, mm; a fit-point spline's end must be free or held by a tangency or curvature continuity), `segment_length` (`segment`), `segment_angle` (`segment`, `to` as for Parallel), `extension` (`line`, `end`: `start` or `end`, `point`: a point on the line; how far the line runs on past it, zero or more); `value` (default: what it measures now), `driven` (default false; a driven one takes no `value`; it gets a read-only reference parameter `d<n>`, [below](#driven-dimensions-of-a-3d-sketch)) | `made` the dimension; a driving one's value is a parameter owned by the sketch, or the named parameter given; `Add Dimension` |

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

- Dimensions as `sketch3d.add_dimension` takes them, with `id` and, when
  driving, `value` (the parameter's name); a driven one with `reference`
  (its reference parameter's name).

#### 3D sketch commands > Drawing in a 3D sketch > The application's drawing tools

The drawing tools of the application (app/COMMANDS.md "3D sketch drawing
tools") send these commands as an API client would: a Line's typed Offsets
as `offsets` (a field not typed `null`, a typed 0 kept as a driving 0),
Axis and Length as `axis`, `sense` and `length`, Keep Axis as `axis` and
`sense`, Keep Plane as `normal_axis` and `normal_sense`, a snap's source as
`start_source`, `end_source` or `source`; what a curve's command does not
take follows it in the same undo step, merged with `merge_undo` (`Add Line
in 3DSketch1`): an attachment of a spline point or an arc's centre
(`sketch3d.attach`), a relation of a new point with the sketch's own curve
(`point_on`, `midpoint`), an offset typed for an arc's or a spline's point
(`sketch3d.add_dimension` of type `offset` from the point before it). No
command is only the tools'. The 3D Sketch Palette's Text Height is a plain
field that evaluates what is typed once. Tests:
`core/model-tests/api/src/sketch3d_tests.rs`
(`the_drawing_tools_commands_make_one_step_each`: offsets with an explicit
zero, Axis and Length, a free end's two degrees of freedom, a merged Point
on Curve undone as one step, a spline point's offset, a Center Point Arc
with Keep Plane, radius and arc length) and CLI `sketch3d_tools` (the same
on the geometry kernel with a Midpoint snap of a box edge that follows the
box).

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
