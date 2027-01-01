{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.arc3d",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.arc3d.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.arc3d.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.arc3d.json)

## Input JSON Schema

Draw an exact circular arc through three world points: it starts at \`start\`, bends through \`through\` and ends at \`end\`. Needs 3D Sketch on for the sketch (\`sketch.options\` with \`sketch\_3d: true\`). One undo step. Three points on one line, or two that are the same point, stay the handler's to refuse.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` end ` | [` PointExpr3 `](#input-json-schema-type-pointexpr3) | Yes | The arc's other end, as a world point \[x, y, z\] in mm. |  |
| ` start ` | [` PointExpr3 `](#input-json-schema-type-pointexpr3) | Yes | The arc's first end, as a world point \[x, y, z\] in mm. |  |
| ` through ` | [` PointExpr3 `](#input-json-schema-type-pointexpr3) | Yes | A point the arc bends through, between its two ends, as a world point \[x, y, z\] in mm. |  |
| ` id ` | [` DrawId `](#input-json-schema-type-drawid) | No | Optional name for the arc, unique within this sketch. The same 512-byte limit and character restrictions apply as for \`sketch.line3d\`. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch to draw in: its feature id or its name. Default: the one being edited. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type DrawId

` string `

An id for the new geometry, such as "base". It may not hold \`\|\`, \`,\`, \`~\`, \`#\` or \`\]\`, which a face name made from it would read as its own.


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type PointExpr3

` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` object `

A point: \[x, y, z\] or \{"x", "y", "z"\}, each a number in mm or a length expression.

- ` anyOf 1 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` object `
    - ` x ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` y ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` z ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawId": {
      "description": "An id for the new geometry, such as \"base\". It may not hold `|`, `,`, `~`, `#` or `]`, which a face name made from it would read as its own.",
      "type": "string"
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
    "PointExpr3": {
      "anyOf": [
        {
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "$ref": "#/$defs/LengthExpr"
            },
            "y": {
              "$ref": "#/$defs/LengthExpr"
            },
            "z": {
              "$ref": "#/$defs/LengthExpr"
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
      "description": "A point: [x, y, z] or {\"x\", \"y\", \"z\"}, each a number in mm or a length expression."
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
  "description": "Draw an exact circular arc through three world points: it starts at `start`, bends\nthrough `through` and ends at `end`. Needs 3D Sketch on for the sketch\n(`sketch.options` with `sketch_3d: true`). One undo step. Three points on one line, or\ntwo that are the same point, stay the handler's to refuse.",
  "properties": {
    "end": {
      "$ref": "#/$defs/PointExpr3",
      "description": "The arc's other end, as a world point [x, y, z] in mm."
    },
    "id": {
      "$ref": "#/$defs/DrawId",
      "description": "Optional name for the arc, unique within this sketch. The same 512-byte limit and\ncharacter restrictions apply as for `sketch.line3d`."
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
      "description": "The sketch to draw in: its feature id or its name. Default: the one being edited."
    },
    "start": {
      "$ref": "#/$defs/PointExpr3",
      "description": "The arc's first end, as a world point [x, y, z] in mm."
    },
    "through": {
      "$ref": "#/$defs/PointExpr3",
      "description": "A point the arc bends through, between its two ends, as a world point [x, y, z] in mm."
    }
  },
  "required": [
    "start",
    "through",
    "end"
  ],
  "title": "Arc3dParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.line3d\`, \`sketch.spline3d\`, \`sketch.spline3d.control\_point\`, \`sketch.arc3d\` and \`sketch.blend\_curve3d\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | The constraints made (#10608): the Coincident joints to the drawn 3D ends it meets, and a Fix that holds each point placed by expressions where they put it. |  |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the curves drawn: one per segment for a line, one for a spline or an arc. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`, and \`wires\` when there are any. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` created `

- ` anyOf 1 ` — [` Created `](#output-json-schema-type-created)
- ` anyOf 2 ` — ` null `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Created

` object `

What a command added to its sketch: the ids that the sketch has now and did not before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | Constraint ids, dimensions not among them. |  |
| ` curves ` | ` array ` of (` string `) | Yes | Curve ids. |  |
| ` dimensions ` | ` array ` of (` string `) | Yes | Dimension ids. |  |
| ` points ` | ` array ` of (` string `) | Yes | Point ids. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` wires ` | ` array ` of (` string `) | No | The ids of 3D curves, when the command made any. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Created": {
      "description": "What a command added to its sketch: the ids that the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.line3d`, `sketch.spline3d`, `sketch.spline3d.control_point`, `sketch.arc3d` and\n`sketch.blend_curve3d` return.",
  "properties": {
    "constraints": {
      "description": "The constraints made (#10608): the Coincident joints to the drawn 3D ends it meets, and a Fix\nthat holds each point placed by expressions where they put it.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "created": {
      "anyOf": [
        {
          "$ref": "#/$defs/Created"
        },
        {
          "type": "null"
        }
      ],
      "description": "Everything the call added to the sketch: `{points, curves, constraints, dimensions}`, and\n`wires` when there are any."
    },
    "curves": {
      "description": "The ids of the curves drawn: one per segment for a line, one for a spline or an arc.",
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
  "title": "Curves3dResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
start, through, end: [x,y,z] world points (coordinates numbers or expressions as for sketch.line3d). id?: unique name for the arc. Draws an exact circular arc from start to end through the middle point (needs 3D Sketch on). Stored exactly (centre, radius, angles), so path consumers can treat it as a true arc. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "arc3",
  "id": "sketch.arc3d",
  "label": "3D Arc",
  "panel": "",
  "params": "start, through, end: [x,y,z] world points (coordinates numbers or expressions as for sketch.line3d). id?: unique name for the arc. Draws an exact circular arc from start to end through the middle point (needs 3D Sketch on). Stored exactly (centre, radius, angles), so path consumers can treat it as a true arc. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Sketch",
      "in_menu": true,
      "label": "3D Arc",
      "tab": "Model"
    }
  ],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | metadata changed | input: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | output: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | input: modified, output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
