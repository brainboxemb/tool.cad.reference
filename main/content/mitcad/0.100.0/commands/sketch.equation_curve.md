{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.equation_curve",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.equation_curve.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.equation_curve.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.equation_curve.json)

## Native command JSON Schema

Equation Curve: a curve given by formulas in the design's expression language with its parameters, drawn as a fit point spline through fixed points the formulas place, as many as keep it within the tolerance (at most 200; a warning names the deviation reached). Inside a formula the variable (x of an explicit curve, t otherwise) is a plain number unless variable\_unit makes it a length or an angle: x in the design's length unit, a polar curve's t in radians, and sin, cos and tan take plain numbers in radians; a formula gives a length or a plain number in the length unit. The points follow the parameters the formulas name before every solve; other curves may share its end points. A curve that returns to its start is closed and smooth there. Refused in words: a formula that does not read or names an unknown parameter, a value that is not finite inside the range, an empty or reversed range, a profile curve that crosses itself (a construction one gets a warning). Result: the editing commands' fields, made (the curve), curve, points, point\_count, closed, deviation (mm), capped. Its reference: model\_reference \{"command": "sketch.equation\_curve"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.equation_curve" ` | Yes |  |  |
| ` end ` | ` number \| string ` | Yes | The end of the range, greater than the start: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` start ` | ` number \| string ` | Yes | The start of the range: an explicit curve's x (a length), a polar curve's angle, a parametric curve's t (a plain number, or what variable\_unit makes it): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` construction ` | ` boolean ` | No | Construction geometry (left out of profiles) | default: ` false ` |
| ` mode ` | ` string ` | No | explicit (the default): y of x; parametric: x and y of t; polar: r of the angle t | enum: ` ["explicit", "parametric", "polar"] ` |
| ` r ` | ` string ` | No | A polar curve's r(t) |  |
| ` tolerance ` | ` number ` | No | How far the spline may be from the formulas, mm (0.01 when left out) |  |
| ` variable_unit ` | ` string ` | No | What the variable is inside the formulas and the range: none (the default) a plain number; length (an explicit x or a parametric t) a length, so t^2 / (10 mm) is a length and the range reads as lengths (numbers mm); angle (a parametric or polar t) an angle, the range as angles (numbers radians) | enum: ` ["none", "length", "angle"] ` |
| ` x ` | ` string ` | No | A parametric curve's x(t) |  |
| ` y ` | ` string ` | No | An explicit curve's y(x), a parametric curve's y(t) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.equation_curve",
    "end": 2,
    "mode": "parametric",
    "sketch": "F1",
    "start": 0,
    "x": "r*(cos(t)+t*sin(t))",
    "y": "r*(sin(t)-t*cos(t))"
  },
  {
    "cmd": "sketch.equation_curve",
    "end": 10,
    "sketch": "F1",
    "start": -10,
    "y": "x^2/20"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Equation Curve: a curve given by formulas in the design's expression language with its parameters, drawn as a fit point spline through fixed points the formulas place, as many as keep it within the tolerance (at most 200; a warning names the deviation reached). Inside a formula the variable (x of an explicit curve, t otherwise) is a plain number unless variable_unit makes it a length or an angle: x in the design's length unit, a polar curve's t in radians, and sin, cos and tan take plain numbers in radians; a formula gives a length or a plain number in the length unit. The points follow the parameters the formulas name before every solve; other curves may share its end points. A curve that returns to its start is closed and smooth there. Refused in words: a formula that does not read or names an unknown parameter, a value that is not finite inside the range, an empty or reversed range, a profile curve that crosses itself (a construction one gets a warning). Result: the editing commands' fields, made (the curve), curve, points, point_count, closed, deviation (mm), capped. Its reference: model_reference {\"command\": \"sketch.equation_curve\"}.",
  "examples": [
    {
      "cmd": "sketch.equation_curve",
      "end": 2,
      "mode": "parametric",
      "sketch": "F1",
      "start": 0,
      "x": "r*(cos(t)+t*sin(t))",
      "y": "r*(sin(t)-t*cos(t))"
    },
    {
      "cmd": "sketch.equation_curve",
      "end": 10,
      "sketch": "F1",
      "start": -10,
      "y": "x^2/20"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.equation_curve"
    },
    "construction": {
      "default": false,
      "description": "Construction geometry (left out of profiles)",
      "type": "boolean"
    },
    "end": {
      "description": "The end of the range, greater than the start: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "mode": {
      "description": "explicit (the default): y of x; parametric: x and y of t; polar: r of the angle t",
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
      "description": "The start of the range: an explicit curve's x (a length), a polar curve's angle, a parametric curve's t (a plain number, or what variable_unit makes it): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "tolerance": {
      "description": "How far the spline may be from the formulas, mm (0.01 when left out)",
      "type": "number"
    },
    "variable_unit": {
      "description": "What the variable is inside the formulas and the range: none (the default) a plain number; length (an explicit x or a parametric t) a length, so t^2 / (10 mm) is a length and the range reads as lengths (numbers mm); angle (a parametric or polar t) an angle, the range as angles (numbers radians)",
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
    "start",
    "end"
  ],
  "title": "sketch.equation_curve",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.equation_curve` | `sketch`; `mode` (`explicit`, the default, `parametric` or `polar`); the mode's formulas as texts: `y` (explicit, of `x`), `x` and `y` (parametric, of `t`), `r` (polar, of the angle `t`); `start`, `end` (the range: an expression, or a number as commands give values: an explicit curve's `x` in mm, a polar curve's angle in radians, a parametric curve's `t` plain); `tolerance` (mm, 0.01 when left out, from 0.000001 to 10); `construction` (false); `variable_unit` (`none`, the default, `length` or `angle`: [a variable with a unit](#equation-curve-variables-with-a-unit)) | a fit point spline through points the formulas place, following the parameters; one undo step `Add Equation Curve to <sketch>`; result: the editing commands' fields, `made` (the curve), `curve`, `points` (its points in order), `point_count`, `closed`, `deviation` (the largest distance of the spline from the formulas found, mm), `capped` (the points reached the most a curve takes with the deviation still above the tolerance); see [Equation curves in a sketch](#equation-curves-in-a-sketch) |

### Sketch commands > Equation curves in a sketch

An equation curve is a curve given by formulas in the design's
expression language with its parameters: an explicit `y = f(x)`, a
parametric `x(t), y(t)` or a polar `r(t)` over a range. It is drawn as a
fit point spline (`fitted_spline`) through points the formulas place; the
sketch keeps the formulas beside the spline, in its `equations`, and
places the points again from them whenever a parameter they use, or a
table they look values up in, changes.
`sketch.equation_curve` makes one, `sketch.edit_equation_curve` changes
it (their fields and results: the rows above); both are model commands
of their own (classes). One undo step each: `Add Equation Curve to
<sketch>` and `Edit Equation Curve in <sketch>`; the work steps' kinds are
`equation_curve` and `edit_equation_curve` (the edit's step names the
curve as `changed`). Code: `core/sketch/src/equation.rs` (the record, the
formulas, the points and the edits), `core/model/src/features/sketch.rs`
(the evaluation places them before the solve),
`core/model/src/document/equation_curves.rs` (a renamed parameter renamed
in the formulas), `core/model/src/document/parameter_readers.rs` (a
parameter they use is not deleted: `parameter Rise is used by an Equation
Curve of Sketch1`; a feature's own one stays as a user parameter when the
feature is deleted), `core/model/src/document/table_readers.rs` (a renamed
table or column too; a table they read is not deleted) and
`core/model-api/src/sketch.rs` (the commands).

```json
{"cmd": "sketch.equation_curve", "sketch": "F1", "mode": "parametric",
 "x": "r*(cos(t)+t*sin(t))", "y": "r*(sin(t)-t*cos(t))", "start": 0, "end": 2}
{"cmd": "sketch.equation_curve", "sketch": "F1", "mode": "polar",
 "r": "a + b*t", "start": "0 deg", "end": "720 deg"}
{"cmd": "sketch.edit_equation_curve", "sketch": "F1", "curve": "c9", "y": "x^2/10"}
```
