{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "sketch.edit_equation_curve",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/sketch.edit_equation_curve.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/sketch.edit_equation_curve.json)

Equation curves in a sketch

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/sketch.edit_equation_curve.json)

## Native command JSON Schema

Edit Equation Curve: changes an equation curve's mode, formulas, range, tolerance or construction; each field left out stays as it is. Its points are placed again, as many as the tolerance needs; the start point, and the end point of an open curve, keep their ids, so geometry joined there stays joined. Refused as sketch.equation\_curve refuses. Result: as sketch.equation\_curve's. Its reference: model\_reference \{"command": "sketch.edit\_equation\_curve"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.edit_equation_curve" ` | Yes |  |  |
| ` curve ` | ` string ` | Yes | The equation curve (c\<n\>, the sketch query's equations) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` construction ` | ` boolean ` | No | Construction geometry (left out of profiles) | default: ` false ` |
| ` end ` | ` number \| string ` | No | The end of the range: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` mode ` | ` string ` | No | explicit: y of x; parametric: x and y of t; polar: r of the angle t | enum: ` ["explicit", "parametric", "polar"] ` |
| ` r ` | ` string ` | No | A polar curve's r(t) |  |
| ` start ` | ` number \| string ` | No | The start of the range: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` tolerance ` | ` number ` | No | How far the spline may be from the formulas, mm |  |
| ` variable_unit ` | ` string ` | No | What the variable is: none a plain number, length or angle (as sketch.equation\_curve's) | enum: ` ["none", "length", "angle"] ` |
| ` x ` | ` string ` | No | A parametric curve's x(t) |  |
| ` y ` | ` string ` | No | An explicit curve's y(x), a parametric curve's y(t) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.edit_equation_curve",
    "curve": "c9",
    "sketch": "F1",
    "y": "x^2/10"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Edit Equation Curve: changes an equation curve's mode, formulas, range, tolerance or construction; each field left out stays as it is. Its points are placed again, as many as the tolerance needs; the start point, and the end point of an open curve, keep their ids, so geometry joined there stays joined. Refused as sketch.equation_curve refuses. Result: as sketch.equation_curve's. Its reference: model_reference {\"command\": \"sketch.edit_equation_curve\"}.",
  "examples": [
    {
      "cmd": "sketch.edit_equation_curve",
      "curve": "c9",
      "sketch": "F1",
      "y": "x^2/10"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.edit_equation_curve"
    },
    "construction": {
      "default": false,
      "description": "Construction geometry (left out of profiles)",
      "type": "boolean"
    },
    "curve": {
      "description": "The equation curve (c<n>, the sketch query's equations)",
      "type": "string"
    },
    "end": {
      "description": "The end of the range: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "mode": {
      "description": "explicit: y of x; parametric: x and y of t; polar: r of the angle t",
      "enum": [
        "explicit",
        "parametric",
        "polar"
      ],
      "type": "string"
    },
    "r": {
      "description": "A polar curve's r(t)",
      "type": "string"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "start": {
      "description": "The start of the range: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "tolerance": {
      "description": "How far the spline may be from the formulas, mm",
      "type": "number"
    },
    "variable_unit": {
      "description": "What the variable is: none a plain number, length or angle (as sketch.equation_curve's)",
      "enum": [
        "none",
        "length",
        "angle"
      ],
      "type": "string"
    },
    "x": {
      "description": "A parametric curve's x(t)",
      "type": "string"
    },
    "y": {
      "description": "An explicit curve's y(x), a parametric curve's y(t)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "curve"
  ],
  "title": "sketch.edit_equation_curve",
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

Equation curves in a sketch

| command | fields | result |
|---|---|---|
| `sketch.edit_equation_curve` | `sketch`, `curve`; any of `mode`, `x`, `y`, `r`, `start`, `end`, `tolerance`, `construction`, `variable_unit` (each left out stays as it is; the formulas a new mode does not use are dropped) | as `sketch.equation_curve`'s, without `made` |

### Sketch commands > Tangent handles of fit point splines

- An equation curve (mitcad#2237, mitcad#2741) is a `fitted_spline` its
  formulas shape: the query lists no `handles` for it, and
  `sketch.set_spline_tangent` refuses an own tangent on it ("an equation
  curve follows its formulas and has
  no tangent handles: change its formulas"); `sketch.edit_equation_curve`
  changes it.

## Equation curves in a sketch

```json
{"cmd": "sketch.equation_curve", "sketch": "F1", "mode": "parametric",
 "x": "r*(cos(t)+t*sin(t))", "y": "r*(sin(t)-t*cos(t))", "start": 0, "end": 2}
{"cmd": "sketch.equation_curve", "sketch": "F1", "mode": "polar",
 "r": "a + b*t", "start": "0 deg", "end": "720 deg"}
{"cmd": "sketch.edit_equation_curve", "sketch": "F1", "curve": "c9", "y": "x^2/10"}
```

- **Kept joined across an edit.** `sketch.edit_equation_curve` keeps the
  start point's id, and an open curve's end point's, so geometry joined
  there stays joined; points it no longer needs are deleted with the
  constraints on them, unless another curve uses them (they then stay, no
  longer fixed).

### Equation curves in a sketch > Equation curve variables with a unit

- **`sketch.edit_equation_curve`** keeps the unit when `variable_unit` is
  left out; a unit given changes how the range kept and the formulas
  read.
