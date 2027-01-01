{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.spline.control_point",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.spline.control_point.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.spline.control_point.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.spline.control_point.json)

## Input JSON Schema

Draw a control point spline (\`sketch.spline.control\_point\`) of a degree from 1 to 9, a cubic by default, shaped by its control points (#12323).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` points ` | [` SplinePoints `](#input-json-schema-type-splinepoints) | Yes | The control points. |  |
| ` construction ` | ` boolean \| null ` | No | Make it construction geometry. Default: false. | default: ` null ` |
| ` control_polygon ` | ` boolean \| null ` | No | Create the spline's selectable construction sides in the same edit. Default: false. | default: ` null ` |
| ` degree ` | [` SplineDegree `](#input-json-schema-type-splinedegree) | No | The degree, from 1 to 9. Default: 3, a cubic. |  |
| ` periodic ` | [` Periodic `](#input-json-schema-type-periodic) | No | Close the control polygon into a loop. Default: false. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Periodic

` boolean `

Close the spline. A fit spline passes smoothly through its points (cubic, at least 3 distinct points); a control point spline wraps its control polygon into a loop (degree 3 to 9, at least degree + 1 points). Default: false.


#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type SnapPoint

[` Point2 `](#input-json-schema-type-point2) \| ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` string ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

A sketch point: \[x, y\] in mm (a coordinate may be an expression), an existing point's id ("l1.end"), \{ref\} or \{at\}, a snap as text ("mid:\<line\>", "on:\<curve\>:x,y", "x:\<a\>+\<b\>:x,y", "vertex:x,y,z"), or a model \{vertex\} or \{on\_edge\}.

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): \[x, y\] where a coordinate may be an expression over the design's parameters and the sketch's other points ("p1.x"), such as \["w / 2", 5\]: a point that follows the parameters and is fixed; text naming no parameter, such as "5", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the point. minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 3 ` — ` string `: An existing point's id such as "l1.end" or "p3", or a snap such as "mid:l1".
- ` anyOf 4 ` — ` object `: An existing point by id.
    - ` ref ` — ` string ` (required in this object)
- ` anyOf 5 ` — ` object `: A point by place.
    - ` at ` — [` Point2 `](#input-json-schema-type-point2) (required in this object)
- ` anyOf 6 ` — ` object `: A model vertex \[x, y, z\] in mm, projected into the sketch.
    - ` vertex ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 7 ` — ` object `: A point on a model edge \[x, y, z\] in mm, projected into the sketch.
    - ` on_edge ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)

#### Input JSON Schema type SplineDegree

` integer `

The spline's degree: 3 is a cubic. A spline with fewer than degree + 1 control points takes the highest degree they allow; a closed one takes degree 3 to 9. Default: 3. default: ` 3 `; minimum: ` 1 `; maximum: ` 9 `


#### Input JSON Schema type SplinePoints

` array ` of ([` SnapPoint `](#input-json-schema-type-snappoint))

The spline's points, 2 to 500, each \[x, y\], a point id or a snap; consecutive points must differ. minItems: ` 2 `; maxItems: ` 500 `

- ` Array item ` — [` SnapPoint `](#input-json-schema-type-snappoint)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
    },
    "Periodic": {
      "description": "Close the spline. A fit spline passes smoothly through its points (cubic, at least 3 distinct points); a control point spline wraps its control polygon into a loop (degree 3 to 9, at least degree + 1 points). Default: false.",
      "type": "boolean"
    },
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
    },
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    },
    "SketchTarget": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "The sketch: its feature id or its name (default: the one being edited)."
    },
    "SnapPoint": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "description": "[x, y] where a coordinate may be an expression over the design's parameters and the sketch's other points (\"p1.x\"), such as [\"w / 2\", 5]: a point that follows the parameters and is fixed; text naming no parameter, such as \"5\", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the point.",
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "description": "An existing point's id such as \"l1.end\" or \"p3\", or a snap such as \"mid:l1\".",
          "type": "string"
        },
        {
          "description": "An existing point by id.",
          "properties": {
            "ref": {
              "type": "string"
            }
          },
          "required": [
            "ref"
          ],
          "type": "object"
        },
        {
          "description": "A point by place.",
          "properties": {
            "at": {
              "$ref": "#/$defs/Point2"
            }
          },
          "required": [
            "at"
          ],
          "type": "object"
        },
        {
          "description": "A model vertex [x, y, z] in mm, projected into the sketch.",
          "properties": {
            "vertex": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "vertex"
          ],
          "type": "object"
        },
        {
          "description": "A point on a model edge [x, y, z] in mm, projected into the sketch.",
          "properties": {
            "on_edge": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "on_edge"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point: [x, y] in mm (a coordinate may be an expression), an existing point's id (\"l1.end\"), {ref} or {at}, a snap as text (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", \"vertex:x,y,z\"), or a model {vertex} or {on_edge}."
    },
    "SplineDegree": {
      "default": 3,
      "description": "The spline's degree: 3 is a cubic. A spline with fewer than degree + 1 control points takes the highest degree they allow; a closed one takes degree 3 to 9. Default: 3.",
      "maximum": 9,
      "minimum": 1,
      "type": "integer"
    },
    "SplinePoints": {
      "description": "The spline's points, 2 to 500, each [x, y], a point id or a snap; consecutive points must differ.",
      "items": {
        "$ref": "#/$defs/SnapPoint"
      },
      "maxItems": 500,
      "minItems": 2,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draw a control point spline (`sketch.spline.control_point`) of a degree from 1 to 9, a cubic\nby default, shaped by its control points (#12323).",
  "properties": {
    "construction": {
      "default": null,
      "description": "Make it construction geometry. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "control_polygon": {
      "default": null,
      "description": "Create the spline's selectable construction sides in the same edit. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "degree": {
      "$ref": "#/$defs/SplineDegree",
      "description": "The degree, from 1 to 9. Default: 3, a cubic."
    },
    "periodic": {
      "$ref": "#/$defs/Periodic",
      "description": "Close the control polygon into a loop. Default: false."
    },
    "points": {
      "$ref": "#/$defs/SplinePoints",
      "description": "The control points."
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch (default: the one being edited)."
    }
  },
  "required": [
    "points"
  ],
  "title": "ControlPointDegreeSplineParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the creation commands return: what they made and the sketch's solve.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | The ids of the constraints made. |  |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the curves made. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` not specified ` | No | What it added: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the creation commands return: what they made and the sketch's solve.",
  "properties": {
    "constraints": {
      "description": "The ids of the constraints made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "created": {
      "description": "What it added: `{points, curves, constraints, dimensions}`."
    },
    "curves": {
      "description": "The ids of the curves made.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "curves",
    "constraints",
    "sketch"
  ],
  "title": "DrawResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
points: control points (2…500); degree?: whole number 1…9 (default 3, a cubic; fewer than degree + 1 points take the highest degree they allow); periodic?: boolean (default false): closes the control polygon into a loop (degree 3 to 9, at least degree + 1 points); control_polygon?: create selectable construction sides (default false); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "spline_cv",
  "id": "sketch.spline.control_point",
  "label": "Control Point Spline",
  "panel": "CREATE",
  "params": "points: control points (2…500); degree?: whole number 1…9 (default 3, a cubic; fewer than degree + 1 points take the highest degree they allow); periodic?: boolean (default false): closes the control polygon into a loop (degree 3 to 9, at least degree + 1 points); control_polygon?: create selectable construction sides (default false); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Control Point Spline",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
