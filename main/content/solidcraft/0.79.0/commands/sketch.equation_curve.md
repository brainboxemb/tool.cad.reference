{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.equation_curve",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.equation_curve.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.equation_curve.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.equation_curve.json)

## Input JSON Schema

Draw a curve from formulas: x(t) and y(t) over a range of t, or y = f(x) over a range of x; with a \`z\` formula, a 3D curve of x(t), y(t) and z(t).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` construction ` | ` boolean \| null ` | No | Make it construction geometry. Default false. | default: ` null ` |
| ` coordinates ` | [` EquationCoordinates `](#input-json-schema-type-equationcoordinates) \| ` null ` | No | What \`x\`, \`y\` and \`z\` give: x, y and z themselves, or distances and angles. The explicit form takes only "cartesian". Default "cartesian". |  |
| ` end ` | [` Formula `](#input-json-schema-type-formula) \| ` null ` | No | Where the variable ends, as \`start\`. Required. |  |
| ` explicit ` | ` boolean \| null ` | No | The explicit form, y = f(x): \`y\` is a formula of x and \`x\` is left out. Default false. | default: ` null ` |
| ` sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) | No | The sketch (default: the one being edited). |  |
| ` start ` | [` Formula `](#input-json-schema-type-formula) \| ` null ` | No | Where the variable starts: a number, an angle (giving its number of radians), or a length (giving its number in the design's unit). Required. |  |
| ` tolerance ` | [` EquationTolerance `](#input-json-schema-type-equationtolerance) \| ` null ` | No | How far (mm) the curve may stray from its formulas. Default 0.01. |  |
| ` variable_unit ` | [` EquationVariableUnit `](#input-json-schema-type-equationvariableunit) \| ` null ` | No | What the variable is in the formulas. Default "number". |  |
| ` x ` | [` Formula `](#input-json-schema-type-formula) \| ` null ` | No | x(t), a formula of t. Leave it out with \`explicit: true\`. Bare trig arguments read degrees; use \`cos(t rad)\` and \`sin(t rad)\` for a radian parameter. |  |
| ` y ` | [` Formula `](#input-json-schema-type-formula) \| ` null ` | No | y(t), a formula of t; or f(x), a formula of x, with \`explicit: true\`. Required. Bare trig arguments read degrees; use \`sin(t rad)\` (or \`sin(x rad)\` in the explicit form) for a radian parameter. |  |
| ` z ` | [` Formula `](#input-json-schema-type-formula) \| ` null ` | No | z(t), a formula of t: the curve leaves the sketch plane and becomes a 3D curve, which needs the sketch's 3D Sketch option. The explicit form takes no \`z\`. |  |


### Structure: ` coordinates `

- ` anyOf 1 ` — [` EquationCoordinates `](#input-json-schema-type-equationcoordinates)
- ` anyOf 2 ` — ` null `

### Structure: ` end `

- ` anyOf 1 ` — [` Formula `](#input-json-schema-type-formula)
- ` anyOf 2 ` — ` null `

### Structure: ` start `

- ` anyOf 1 ` — [` Formula `](#input-json-schema-type-formula)
- ` anyOf 2 ` — ` null `

### Structure: ` tolerance `

- ` anyOf 1 ` — [` EquationTolerance `](#input-json-schema-type-equationtolerance)
- ` anyOf 2 ` — ` null `

### Structure: ` variable_unit `

- ` anyOf 1 ` — [` EquationVariableUnit `](#input-json-schema-type-equationvariableunit)
- ` anyOf 2 ` — ` null `

### Structure: ` x `

- ` anyOf 1 ` — [` Formula `](#input-json-schema-type-formula)
- ` anyOf 2 ` — ` null `

### Structure: ` y `

- ` anyOf 1 ` — [` Formula `](#input-json-schema-type-formula)
- ` anyOf 2 ` — ` null `

### Structure: ` z `

- ` anyOf 1 ` — [` Formula `](#input-json-schema-type-formula)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type EquationCoordinates

` string `

What the formulas give. "cartesian": x, y and z. "cylindrical": \`x\` is rho, the distance from the z axis; \`y\` is phi, the angle about it from x; \`z\` is the height, or left out for a plane curve in polar coordinates. "spherical": \`x\` is r, the distance from the origin; \`y\` is theta, the angle from the z axis; \`z\` is phi, the angle about it from x. A plain angle is in degrees. Default "cartesian". enum: ` ["cartesian", "cylindrical", "spherical"] `


#### Input JSON Schema type EquationTolerance

` number `

How far (mm) the curve may stray from its formulas: 0.0001 to 10. Default 0.01. minimum: ` 0.0001 `; maximum: ` 10.0 `


#### Input JSON Schema type EquationVariableUnit

` string `

What the variable is in the formulas. "number": a plain number. "range": a length, as the range is; start and end must then both be lengths, or one a length and the other a plain number, which is in the design's unit. Default "number". enum: ` ["number", "range"] `


#### Input JSON Schema type Formula

` number ` \| ` string `

An expression in the design's expression language and parameters, such as "r \* cos(t)" or "2 \* pi", or a number.

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 1024 `; pattern: ` "\\S" `

#### Input JSON Schema type SketchRef

` number \| string `

A sketch's feature id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "EquationCoordinates": {
      "description": "What the formulas give. \"cartesian\": x, y and z. \"cylindrical\": `x` is rho, the distance from the z axis; `y` is phi, the angle about it from x; `z` is the height, or left out for a plane curve in polar coordinates. \"spherical\": `x` is r, the distance from the origin; `y` is theta, the angle from the z axis; `z` is phi, the angle about it from x. A plain angle is in degrees. Default \"cartesian\".",
      "enum": [
        "cartesian",
        "cylindrical",
        "spherical"
      ],
      "type": "string"
    },
    "EquationTolerance": {
      "description": "How far (mm) the curve may stray from its formulas: 0.0001 to 10. Default 0.01.",
      "maximum": 10.0,
      "minimum": 0.0001,
      "type": "number"
    },
    "EquationVariableUnit": {
      "description": "What the variable is in the formulas. \"number\": a plain number. \"range\": a length, as the range is; start and end must then both be lengths, or one a length and the other a plain number, which is in the design's unit. Default \"number\".",
      "enum": [
        "number",
        "range"
      ],
      "type": "string"
    },
    "Formula": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 1024,
          "minLength": 1,
          "pattern": "\\S",
          "type": "string"
        }
      ],
      "description": "An expression in the design's expression language and parameters, such as \"r * cos(t)\" or \"2 * pi\", or a number."
    },
    "SketchRef": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draw a curve from formulas: x(t) and y(t) over a range of t, or y = f(x) over a range of x;\nwith a `z` formula, a 3D curve of x(t), y(t) and z(t).",
  "properties": {
    "construction": {
      "default": null,
      "description": "Make it construction geometry. Default false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "coordinates": {
      "anyOf": [
        {
          "$ref": "#/$defs/EquationCoordinates"
        },
        {
          "type": "null"
        }
      ],
      "description": "What `x`, `y` and `z` give: x, y and z themselves, or distances and angles. The explicit\nform takes only \"cartesian\". Default \"cartesian\"."
    },
    "end": {
      "anyOf": [
        {
          "$ref": "#/$defs/Formula"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where the variable ends, as `start`. Required."
    },
    "explicit": {
      "default": null,
      "description": "The explicit form, y = f(x): `y` is a formula of x and `x` is left out. Default false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sketch": {
      "$ref": "#/$defs/SketchRef",
      "description": "The sketch (default: the one being edited)."
    },
    "start": {
      "anyOf": [
        {
          "$ref": "#/$defs/Formula"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where the variable starts: a number, an angle (giving its number of radians), or a length\n(giving its number in the design's unit). Required."
    },
    "tolerance": {
      "anyOf": [
        {
          "$ref": "#/$defs/EquationTolerance"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far (mm) the curve may stray from its formulas. Default 0.01."
    },
    "variable_unit": {
      "anyOf": [
        {
          "$ref": "#/$defs/EquationVariableUnit"
        },
        {
          "type": "null"
        }
      ],
      "description": "What the variable is in the formulas. Default \"number\"."
    },
    "x": {
      "anyOf": [
        {
          "$ref": "#/$defs/Formula"
        },
        {
          "type": "null"
        }
      ],
      "description": "x(t), a formula of t. Leave it out with `explicit: true`. Bare trig arguments read\ndegrees; use `cos(t rad)` and `sin(t rad)` for a radian parameter."
    },
    "y": {
      "anyOf": [
        {
          "$ref": "#/$defs/Formula"
        },
        {
          "type": "null"
        }
      ],
      "description": "y(t), a formula of t; or f(x), a formula of x, with `explicit: true`. Required.\nBare trig arguments read degrees; use `sin(t rad)` (or `sin(x rad)` in the\nexplicit form) for a radian parameter."
    },
    "z": {
      "anyOf": [
        {
          "$ref": "#/$defs/Formula"
        },
        {
          "type": "null"
        }
      ],
      "description": "z(t), a formula of t: the curve leaves the sketch plane and becomes a 3D curve, which\nneeds the sketch's 3D Sketch option. The explicit form takes no `z`."
    }
  },
  "title": "EquationCurveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.equation\_curve\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` closed ` | ` boolean ` | Yes | The curve ends where it starts and closes smoothly there. |  |
| ` curve ` | ` string ` | Yes | The new curve's id. |  |
| ` curves ` | ` array ` of (` string `) | Yes | The new curve's id, as a list (as other drawing commands return it). |  |
| ` deviation ` | ` number ` | Yes | The largest distance (mm) found between the spline and the formulas. | format: ` "double" ` |
| ` points ` | ` integer ` | Yes | How many points the spline goes through (a closed curve's start counted once), or how many fit points a 3D curve is drawn through. | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` not specified ` | No | What it added: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.equation_curve` returns.",
  "properties": {
    "closed": {
      "description": "The curve ends where it starts and closes smoothly there.",
      "type": "boolean"
    },
    "created": {
      "description": "What it added: `{points, curves, constraints, dimensions}`."
    },
    "curve": {
      "description": "The new curve's id.",
      "type": "string"
    },
    "curves": {
      "description": "The new curve's id, as a list (as other drawing commands return it).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "deviation": {
      "description": "The largest distance (mm) found between the spline and the formulas.",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "points": {
      "description": "How many points the spline goes through (a closed curve's start counted once), or how many\nfit points a 3D curve is drawn through.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "curves",
    "curve",
    "points",
    "closed",
    "deviation",
    "sketch"
  ],
  "title": "EquationCurveResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
x: x(t), y: y(t): formulas of t in the design's expression language and parameters ("r * (cos(t rad) + t * sin(t rad))"); or explicit: true and y: f(x) alone (no x); z?: z(t): a formula of t too, lifting the curve off the sketch plane into a 3D curve through x(t), y(t) and z(t) in the sketch's own coordinates (as a 3D spline's points), which needs 3D Sketch on (sketch.options sketch_3d: true); the explicit form takes no z; coordinates?: what the three formulas give: "cartesian" (default): x, y, z; "cylindrical": x is rho, the distance from the z axis, y is phi, the angle about it from x, and z the height (without z a plane curve in polar coordinates); "spherical": x is r, the distance from the origin, y is theta, the angle from the z axis, and z is phi, the angle about it from x (z needed); a plain angle is in degrees, as in sin(); not with explicit; start, end: the range of t (or of x): a number or an expression. An angle result gives its number of radians ("360 deg" gives 2 * pi); a length gives its number in the design's unit; tolerance?: mm (default 0.01): how far the curve may stray from the formulas (0.0001 to 10); construction?: bool (a plane curve only); variable_unit?: "number" (default) or "range". Plain numbers in sin(), cos() and tan() read degrees (sin(90) is 1); use rad for radians. A result without a unit is in the design's length unit. With variable_unit "range" it is a length, so a ^ 2 / (4 * t) is a length when a is one: start and end must both be lengths, or one a length and the other a plain number, which is then in the design's unit. Makes a fit point spline through fixed points, or (with z) a drawn 3D curve through fit points, as many as the tolerance needs (up to 500), closed smoothly when it ends where it starts; the points are placed again from the formulas whenever the parameters change. Returns curve, points (how many), closed, deviation (mm); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "equation_curve",
  "id": "sketch.equation_curve",
  "label": "Equation Curve",
  "panel": "CREATE",
  "params": "x: x(t), y: y(t): formulas of t in the design's expression language and parameters (\"r * (cos(t rad) + t * sin(t rad))\"); or explicit: true and y: f(x) alone (no x); z?: z(t): a formula of t too, lifting the curve off the sketch plane into a 3D curve through x(t), y(t) and z(t) in the sketch's own coordinates (as a 3D spline's points), which needs 3D Sketch on (sketch.options sketch_3d: true); the explicit form takes no z; coordinates?: what the three formulas give: \"cartesian\" (default): x, y, z; \"cylindrical\": x is rho, the distance from the z axis, y is phi, the angle about it from x, and z the height (without z a plane curve in polar coordinates); \"spherical\": x is r, the distance from the origin, y is theta, the angle from the z axis, and z is phi, the angle about it from x (z needed); a plain angle is in degrees, as in sin(); not with explicit; start, end: the range of t (or of x): a number or an expression. An angle result gives its number of radians (\"360 deg\" gives 2 * pi); a length gives its number in the design's unit; tolerance?: mm (default 0.01): how far the curve may stray from the formulas (0.0001 to 10); construction?: bool (a plane curve only); variable_unit?: \"number\" (default) or \"range\". Plain numbers in sin(), cos() and tan() read degrees (sin(90) is 1); use rad for radians. A result without a unit is in the design's length unit. With variable_unit \"range\" it is a length, so a ^ 2 / (4 * t) is a length when a is one: start and end must both be lengths, or one a length and the other a plain number, which is then in the design's unit. Makes a fit point spline through fixed points, or (with z) a drawn 3D curve through fit points, as many as the tolerance needs (up to 500), closed smoothly when it ends where it starts; the points are placed again from the formulas whenever the parameters change. Returns curve, points (how many), closed, deviation (mm); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Equation Curve",
      "tab": "Sketch"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
