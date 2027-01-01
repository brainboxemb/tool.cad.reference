{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.arc.tangent",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.arc.tangent.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.arc.tangent.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.arc.tangent.json)

## Input JSON Schema

Draw an arc that leaves the end of a line, arc or spline tangent to it, and ends at \`end\`, held by a tangent constraint; or, from a line, square to it, held by a perpendicular one.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` end ` | [` ArcEnd `](#input-json-schema-type-arcend) | Yes | Where it ends. |  |
| ` start ` | [` SketchPoint `](#input-json-schema-type-sketchpoint) | Yes | Where the arc starts: the end point of a drawn line, arc or spline, by id (\`l1.end\`). |  |
| ` curve ` | ` string \| null ` | No | The curve to be tangent (or square) to. Default: the first drawn curve that ends at \`start\`. | default: ` null ` |
| ` direction ` | [` ArcDirection `](#input-json-schema-type-arcdirection) \| ` null ` | No | How the arc leaves that curve, as the curve runs into \`start\`: \`tangent\`, straight on, or \`left\` or \`right\`, square to it (from a line only). Default: tangent. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` direction `

- ` anyOf 1 ` — [` ArcDirection `](#input-json-schema-type-arcdirection)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ArcDirection

` "tangent" ` \| ` "left" ` \| ` "right" `

How \`sketch.arc.tangent\`'s arc leaves the curve it starts on.

- ` oneOf 1 ` — ` "tangent" `: Straight on, held by a tangent constraint.
- ` oneOf 2 ` — ` "left" `: Square to the line, a quarter turn to its left, held by a perpendicular constraint.
- ` oneOf 3 ` — ` "right" `: Square to the line, a quarter turn to its right, held by a perpendicular constraint.

#### Input JSON Schema type ArcEnd

[` Point2 `](#input-json-schema-type-point2) \| ` string `

Where the arc ends: \[x, y\] in mm (a new point), or an existing point's id such as "l2.start" (the arc ends on that point).

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SketchPoint

[` Point2 `](#input-json-schema-type-point2) \| ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` string ` \| ` object ` \| ` object `

A sketch point: \[x, y\] in mm (a coordinate may be an expression over the design's parameters or over another point's coordinate, "p1.x"), an existing point's id such as "l1.end", or \{ref\} or \{at\}.

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): \[x, y\] where a coordinate may be an expression over the design's parameters and the sketch's other points ("p1.x"), such as \["w / 2", 5\]: a point that follows the parameters and is fixed; text naming no parameter, such as "5", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the point. minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 3 ` — ` string `: An existing point's id such as "l1.end" or "p3", or a snap such as "mid:l1".
- ` anyOf 4 ` — ` object `: An existing point by id.
    - ` ref ` — ` string ` (required in this object)
- ` anyOf 5 ` — ` object `: A point by place.
    - ` at ` — [` Point2 `](#input-json-schema-type-point2) (required in this object)

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "ArcDirection": {
      "description": "How `sketch.arc.tangent`'s arc leaves the curve it starts on.",
      "oneOf": [
        {
          "const": "tangent",
          "description": "Straight on, held by a tangent constraint.",
          "type": "string"
        },
        {
          "const": "left",
          "description": "Square to the line, a quarter turn to its left, held by a perpendicular constraint.",
          "type": "string"
        },
        {
          "const": "right",
          "description": "Square to the line, a quarter turn to its right, held by a perpendicular constraint.",
          "type": "string"
        }
      ]
    },
    "ArcEnd": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "type": "string"
        }
      ],
      "description": "Where the arc ends: [x, y] in mm (a new point), or an existing point's id such as \"l2.start\" (the arc ends on that point)."
    },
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
    "SketchPoint": {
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
        }
      ],
      "description": "A sketch point: [x, y] in mm (a coordinate may be an expression over the design's parameters or over another point's coordinate, \"p1.x\"), an existing point's id such as \"l1.end\", or {ref} or {at}."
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draw an arc that leaves the end of a line, arc or spline tangent to it, and ends at `end`,\nheld by a tangent constraint; or, from a line, square to it, held by a perpendicular one.",
  "properties": {
    "curve": {
      "default": null,
      "description": "The curve to be tangent (or square) to. Default: the first drawn curve that ends at `start`.",
      "type": [
        "string",
        "null"
      ]
    },
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/ArcDirection"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "How the arc leaves that curve, as the curve runs into `start`: `tangent`, straight on, or\n`left` or `right`, square to it (from a line only). Default: tangent."
    },
    "end": {
      "$ref": "#/$defs/ArcEnd",
      "description": "Where it ends."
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
    },
    "start": {
      "$ref": "#/$defs/SketchPoint",
      "description": "Where the arc starts: the end point of a drawn line, arc or spline, by id (`l1.end`)."
    }
  },
  "required": [
    "start",
    "end"
  ],
  "title": "ArcTangentParams",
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
start: end point of a line or arc ("l1.end"), end: [x,y] or an existing point's id ("l2.start": the arc ends on that point); curve?: the curve to be tangent to (default: the one ending at start), direction?: tangent (default) | left | right: how the arc leaves that curve; left and right start square to a line, a quarter turn to its left or right as it runs into start, held by a perpendicular constraint; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "arc_tangent",
  "id": "sketch.arc.tangent",
  "label": "Tangent Arc",
  "panel": "CREATE",
  "params": "start: end point of a line or arc (\"l1.end\"), end: [x,y] or an existing point's id (\"l2.start\": the arc ends on that point); curve?: the curve to be tangent to (default: the one ending at start), direction?: tangent (default) | left | right: how the arc leaves that curve; left and right start square to a line, a quarter turn to its left or right as it runs into start, held by a perpendicular constraint; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Tangent Arc",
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
| 0.76.0 | metadata changed | input: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
