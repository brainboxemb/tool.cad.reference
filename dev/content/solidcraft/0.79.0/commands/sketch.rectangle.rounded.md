{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.rectangle.rounded",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.rectangle.rounded.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.rectangle.rounded.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.rectangle.rounded.json)

## Input JSON Schema

Draw an axis-aligned rectangle from two opposite corners, its four corners rounded alike, as one undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` p0 ` | [` CornerPoint `](#input-json-schema-type-cornerpoint) | Yes | One corner of the rectangle before rounding. A coordinate typed as an expression holds the corner where the parameters put it. A snap is not taken. |  |
| ` p1 ` | [` CornerPoint `](#input-json-schema-type-cornerpoint) | Yes | The opposite corner. It must differ from \`p0\` in both x and y, or in at least one coordinate when \`equal\` is true. |  |
| ` radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | The corner radius, in mm: a number or an expression over the design's parameters. Positive and less than half the shorter side. One radius dimension holds it; the other arcs are equal to it. |  |
| ` connect ` | ` boolean \| null ` | No | Make a new point that lands exactly on an existing point (the origin too) coincident with it. Default: true. | default: ` null ` |
| ` construction ` | ` boolean \| null ` | No | Draw construction geometry, which is not part of a profile. Default: false. | default: ` null ` |
| ` equal ` | ` boolean \| null ` | No | Make the initial rectangle square and keep adjacent sides equal. Default: false. The larger pointer extent sets the square size, retaining its quadrant. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch to draw in: its feature id or name. Default: the one being edited. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type CornerPoint

[` Point2 `](#input-json-schema-type-point2) \| ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr))

A corner: \[x, y\] or \{x, y\} in mm, or \[x, y\] where a coordinate is an expression over the design's parameters and the sketch's other points ("p1.x"), such as \["w / 2", 5\]: the corner is then fixed and follows the parameters; text naming no parameter, such as "5", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the corner. Not a point's id or a snap.

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)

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

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "CornerPoint": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "items": {
            "$ref": "#/$defs/LengthExpr"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ],
      "description": "A corner: [x, y] or {x, y} in mm, or [x, y] where a coordinate is an expression over the design's parameters and the sketch's other points (\"p1.x\"), such as [\"w / 2\", 5]: the corner is then fixed and follows the parameters; text naming no parameter, such as \"5\", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the corner. Not a point's id or a snap."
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
  "description": "Draw an axis-aligned rectangle from two opposite corners, its four corners rounded alike, as\none undo step.",
  "properties": {
    "connect": {
      "default": null,
      "description": "Make a new point that lands exactly on an existing point (the origin too) coincident with\nit. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "construction": {
      "default": null,
      "description": "Draw construction geometry, which is not part of a profile. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "equal": {
      "default": null,
      "description": "Make the initial rectangle square and keep adjacent sides equal. Default: false.\nThe larger pointer extent sets the square size, retaining its quadrant.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "p0": {
      "$ref": "#/$defs/CornerPoint",
      "description": "One corner of the rectangle before rounding. A coordinate typed as an expression holds the\ncorner where the parameters put it. A snap is not taken."
    },
    "p1": {
      "$ref": "#/$defs/CornerPoint",
      "description": "The opposite corner. It must differ from `p0` in both x and y, or in at least one\ncoordinate when `equal` is true."
    },
    "radius": {
      "$ref": "#/$defs/LengthExpr",
      "description": "The corner radius, in mm: a number or an expression over the design's parameters. Positive\nand less than half the shorter side. One radius dimension holds it; the other arcs are\nequal to it."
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
      "description": "The sketch to draw in: its feature id or name. Default: the one being edited."
    }
  },
  "required": [
    "p0",
    "p1",
    "radius"
  ],
  "title": "RectRoundedParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.rectangle.rounded\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` arcs ` | ` array ` of (` string `) | Yes | The corner arcs: bottom-left, bottom-right, top-right, top-left. |  |
| ` centre ` | ` string \| null ` | Yes | The point held at the midpoint of the construction diagonal. |  |
| ` constraints ` | ` array ` of (` string `) | Yes | The ids of the constraints added: the rectangle's, then the fillet's (tangencies and the arcs equal to the first). |  |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the four sides, then the four corner arcs. |  |
| ` diagonal ` | ` string \| null ` | Yes | The construction diagonal between opposite corner-arc centres. |  |
| ` param ` | ` string \| null ` | Yes | The parameter that holds the corner radius. |  |
| ` sides ` | [` RectSides `](#output-json-schema-type-rectsides) | Yes | The sides by place. They end at the arcs now; there are no sharp corners to name. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve after the rounding: \`\{solved, dof\}\`. |  |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` expression ` | ` string \| null ` | No | A sheet sketch keeps its radius expression without making a model parameter. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` arcs `

- ` Array item ` — ` string `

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


#### Output JSON Schema type RectSides

` object `

An axis-aligned rectangle's sides by place, as line ids.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bottom ` | ` string \| null ` | Yes | The bottom side (least y). |  |
| ` left ` | ` string \| null ` | Yes | The left side (least x). |  |
| ` right ` | ` string \| null ` | Yes | The right side (greatest x). |  |
| ` top ` | ` string \| null ` | Yes | The top side (greatest y). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
    },
    "RectSides": {
      "description": "An axis-aligned rectangle's sides by place, as line ids.",
      "properties": {
        "bottom": {
          "description": "The bottom side (least y).",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "left": {
          "description": "The left side (least x).",
          "type": [
            "string",
            "null"
          ]
        },
        "right": {
          "description": "The right side (greatest x).",
          "type": [
            "string",
            "null"
          ]
        },
        "top": {
          "description": "The top side (greatest y).",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "bottom",
        "right",
        "top",
        "left"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.rectangle.rounded` returns.",
  "properties": {
    "arcs": {
      "description": "The corner arcs: bottom-left, bottom-right, top-right, top-left.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "centre": {
      "description": "The point held at the midpoint of the construction diagonal.",
      "type": [
        "string",
        "null"
      ]
    },
    "constraints": {
      "description": "The ids of the constraints added: the rectangle's, then the fillet's (tangencies and the\narcs equal to the first).",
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
      "description": "Everything the call added to the sketch: `{points, curves, constraints, dimensions}`."
    },
    "curves": {
      "description": "The ids of the four sides, then the four corner arcs.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "diagonal": {
      "description": "The construction diagonal between opposite corner-arc centres.",
      "type": [
        "string",
        "null"
      ]
    },
    "expression": {
      "description": "A sheet sketch keeps its radius expression without making a model parameter.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param": {
      "description": "The parameter that holds the corner radius.",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sides": {
      "$ref": "#/$defs/RectSides",
      "description": "The sides by place. They end at the arcs now; there are no sharp corners to name."
    },
    "sketch": {
      "description": "The sketch's solve after the rounding: `{solved, dof}`."
    }
  },
  "required": [
    "diagonal",
    "centre",
    "curves",
    "constraints",
    "sketch",
    "sides",
    "arcs",
    "param"
  ],
  "title": "RoundedRectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
p0, p1: opposite corners [x,y] (a coordinate may be an expression over the design's parameters and the sketch's other points ("p1.x"): the corner is fixed and follows them, as in `sketch.rectangle.two_point`; text naming no parameter, such as "5", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the corner); radius: expr (the corner radius, less than half the shorter side); equal?: bool (default false; use the larger corner extent to place a square before checking the radius, and keep adjacent straight sides equal after rounding); construction?. A 2-point rectangle whose four corners are filleted alike: one radius dimension (`param`), the other arcs equal to it. Returns sides {bottom, right, top, left} (line ids) and arcs (the corner arcs: bottom-left, bottom-right, top-right, top-left), diagonal (construction, between the bottom-left and top-right arc centres) and centre (the point held at its midpoint); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; connect?: bool (default true: a new point landing exactly on an existing point, the origin too, is joined to it: merged into it when neither point is special (the origin, linked, fixed, placed by or named in expressions, owned by a pattern or offset), otherwise made coincident with it; a point placed by expressions is not joined; `sketch.point` with an `id` keeps its point and makes it coincident). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "rect_rounded",
  "id": "sketch.rectangle.rounded",
  "label": "Rounded Rectangle",
  "panel": "CREATE",
  "params": "p0, p1: opposite corners [x,y] (a coordinate may be an expression over the design's parameters and the sketch's other points (\"p1.x\"): the corner is fixed and follows them, as in `sketch.rectangle.two_point`; text naming no parameter, such as \"5\", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the corner); radius: expr (the corner radius, less than half the shorter side); equal?: bool (default false; use the larger corner extent to place a square before checking the radius, and keep adjacent straight sides equal after rounding); construction?. A 2-point rectangle whose four corners are filleted alike: one radius dimension (`param`), the other arcs equal to it. Returns sides {bottom, right, top, left} (line ids) and arcs (the corner arcs: bottom-left, bottom-right, top-right, top-left), diagonal (construction, between the bottom-left and top-right arc centres) and centre (the point held at its midpoint); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; connect?: bool (default true: a new point landing exactly on an existing point, the origin too, is joined to it: merged into it when neither point is special (the origin, linked, fixed, placed by or named in expressions, owned by a pattern or offset), otherwise made coincident with it; a point placed by expressions is not joined; `sketch.point` with an `id` keeps its point and makes it coincident). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Rounded Rectangle",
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
| 0.54.1 | metadata changed | input: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | input: modified, output: modified |
| 0.45.0 | metadata changed | input: modified, output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
