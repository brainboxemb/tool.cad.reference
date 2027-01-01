{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.equation_curve.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.equation_curve.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.equation_curve.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.equation_curve.edit.json)

## Input JSON Schema

Change an equation curve's formulas, range or tolerance.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` coordinates ` | [` EquationCoordinates `](#input-json-schema-type-equationcoordinates) \| ` null ` | No | What \`x\`, \`y\` and \`z\` give. Kept when left out; \`explicit: true\` makes it "cartesian". |  |
| ` curve ` | [` EquationCurveId `](#input-json-schema-type-equationcurveid) \| ` null ` | No | The equation curve. Required. |  |
| ` end ` | [` Formula `](#input-json-schema-type-formula) \| ` null ` | No | Where the variable ends. Kept when left out. |  |
| ` explicit ` | ` boolean \| null ` | No | The explicit form, y = f(x). Kept when left out; false needs \`x\` (given or kept). | default: ` null ` |
| ` sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) | No | The sketch (default: the one being edited). |  |
| ` start ` | [` Formula `](#input-json-schema-type-formula) \| ` null ` | No | Where the variable starts. Kept when left out. |  |
| ` tolerance ` | [` EquationTolerance `](#input-json-schema-type-equationtolerance) \| ` null ` | No | How far (mm) the curve may stray from its formulas. Kept when left out. |  |
| ` variable_unit ` | [` EquationVariableUnit `](#input-json-schema-type-equationvariableunit) \| ` null ` | No | What the variable is in the formulas. Kept when left out. |  |
| ` x ` | [` Formula `](#input-json-schema-type-formula) \| ` null ` | No | x(t). Kept when left out; \`explicit: true\` drops it. |  |
| ` y ` | [` Formula `](#input-json-schema-type-formula) \| ` null ` | No | y(t), or f(x) for an explicit curve. Kept when left out. |  |
| ` z ` | [` Formula `](#input-json-schema-type-formula) \| ` null ` | No | z(t): the curve is a 3D curve (of x(t), y(t) and z(t)). Kept when left out; \`explicit: true\` drops it, the explicit form being a plane curve. |  |


### Structure: ` coordinates `

- ` anyOf 1 ` — [` EquationCoordinates `](#input-json-schema-type-equationcoordinates)
- ` anyOf 2 ` — ` null `

### Structure: ` curve `

- ` anyOf 1 ` — [` EquationCurveId `](#input-json-schema-type-equationcurveid)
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


#### Input JSON Schema type EquationCurveId

` string `

An equation curve's id (a curve id of the sketch).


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
    "EquationCurveId": {
      "description": "An equation curve's id (a curve id of the sketch).",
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
  "description": "Change an equation curve's formulas, range or tolerance.",
  "properties": {
    "coordinates": {
      "anyOf": [
        {
          "$ref": "#/$defs/EquationCoordinates"
        },
        {
          "type": "null"
        }
      ],
      "description": "What `x`, `y` and `z` give. Kept when left out; `explicit: true` makes it \"cartesian\"."
    },
    "curve": {
      "anyOf": [
        {
          "$ref": "#/$defs/EquationCurveId"
        },
        {
          "type": "null"
        }
      ],
      "description": "The equation curve. Required."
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
      "description": "Where the variable ends. Kept when left out."
    },
    "explicit": {
      "default": null,
      "description": "The explicit form, y = f(x). Kept when left out; false needs `x` (given or kept).",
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
      "description": "Where the variable starts. Kept when left out."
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
      "description": "How far (mm) the curve may stray from its formulas. Kept when left out."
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
      "description": "What the variable is in the formulas. Kept when left out."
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
      "description": "x(t). Kept when left out; `explicit: true` drops it."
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
      "description": "y(t), or f(x) for an explicit curve. Kept when left out."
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
      "description": "z(t): the curve is a 3D curve (of x(t), y(t) and z(t)). Kept when left out; `explicit:\ntrue` drops it, the explicit form being a plane curve."
    }
  },
  "title": "EquationEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.equation\_curve.edit\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` closed ` | ` boolean ` | Yes | The curve ends where it starts and closes smoothly there. |  |
| ` curve ` | ` string ` | Yes | The curve's id: unchanged, unless the edit changed the curve between a plane curve and a 3D curve (giving \`z\` or \`explicit: true\`), which is a new curve of the sketch. |  |
| ` deviation ` | ` number ` | Yes | The largest distance (mm) found between the spline and the formulas. | format: ` "double" ` |
| ` points ` | ` integer ` | Yes | How many points the spline now goes through (a closed curve's start counted once), or how many fit points a 3D curve is drawn through. | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` not specified ` | No | What the edit added (the new points in between): \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.equation_curve.edit` returns.",
  "properties": {
    "closed": {
      "description": "The curve ends where it starts and closes smoothly there.",
      "type": "boolean"
    },
    "created": {
      "description": "What the edit added (the new points in between): `{points, curves, constraints, dimensions}`."
    },
    "curve": {
      "description": "The curve's id: unchanged, unless the edit changed the curve between a plane curve and a\n3D curve (giving `z` or `explicit: true`), which is a new curve of the sketch.",
      "type": "string"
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
      "description": "How many points the spline now goes through (a closed curve's start counted once), or how\nmany fit points a 3D curve is drawn through.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "curve",
    "points",
    "closed",
    "deviation",
    "sketch"
  ],
  "title": "EquationEditResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
curve: an equation curve's id; x?, y?, z?, coordinates?, explicit?, start?, end?, tolerance?, variable_unit?: as in sketch.equation_curve, each kept when left out (explicit: true drops x, z and coordinates; false needs x). Giving z makes a 3D curve; z: null (or "") drops z and makes the curve a plane one, and explicit: true turns a 3D curve back into a plane curve; such a change makes a new curve, whose id the reply names. Older curves keep their radians convention. The points are chosen again for the new formulas; the curve's start point (and the end point of an open curve) keeps its id, so geometry joined there stays joined. Returns curve, points, closed, deviation; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "equation_curve",
  "id": "sketch.equation_curve.edit",
  "label": "Edit Equation Curve",
  "panel": "",
  "params": "curve: an equation curve's id; x?, y?, z?, coordinates?, explicit?, start?, end?, tolerance?, variable_unit?: as in sketch.equation_curve, each kept when left out (explicit: true drops x, z and coordinates; false needs x). Giving z makes a 3D curve; z: null (or \"\") drops z and makes the curve a plane one, and explicit: true turns a 3D curve back into a plane curve; such a change makes a new curve, whose id the reply names. Older curves keep their radians convention. The points are chosen again for the new formulas; the curve's start point (and the end point of an open curve) keeps its id, so geometry joined there stays joined. Returns curve, points, closed, deviation; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
