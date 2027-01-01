{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.rectangle.edge_center",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.rectangle.edge_center.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.rectangle.edge_center.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.rectangle.edge_center.json)

## Input JSON Schema

Draw a rectangle from the middle of one edge and a corner of the opposite edge (#4798). The edge can run in any direction; the middle stays at the middle of its edge.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchor ` | [` SnapPoint `](#input-json-schema-type-snappoint) | Yes | The middle of the first edge. An existing point's id, or a snap such as \`"mid:l1"\` (the middle of line \`l1\`, whose direction the edge then takes unless \`direction\` or \`line\` is given). |  |
| ` corner ` | [` Point2 `](#input-json-schema-type-point2) | Yes | A corner of the opposite edge, in mm. Its distance from the first edge is the width; its offset along the first edge is half the edge's length. |  |
| ` connect ` | ` boolean \| null ` | No | Make a new point that lands exactly on an existing point (the origin too) coincident with it. Default: true. | default: ` null ` |
| ` construction ` | ` boolean \| null ` | No | Draw construction geometry, which is not part of a profile. Default: false. | default: ` null ` |
| ` direction ` | [` Direction2 `](#input-json-schema-type-direction2) | No | The direction the first edge runs, \`\[dx, dy\]\`, any length but not zero. Wins over \`line\`. |  |
| ` line ` | ` string \| null ` | No | A line the first edge runs parallel to, by id. Used when \`direction\` is not given. One of \`direction\`, \`line\` or a \`"mid:\<line\>"\` anchor is needed. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch to draw in: its feature id or name. Default: the one being edited. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Direction2

` array ` of (` number `) \| ` object `

A direction in the sketch: \[x, y\] or \{"x", "y"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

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

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Direction2": {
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
      "description": "A direction in the sketch: [x, y] or {\"x\", \"y\"}. Only which way it points counts, so it has no unit."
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draw a rectangle from the middle of one edge and a corner of the opposite edge (#4798). The\nedge can run in any direction; the middle stays at the middle of its edge.",
  "properties": {
    "anchor": {
      "$ref": "#/$defs/SnapPoint",
      "description": "The middle of the first edge. An existing point's id, or a snap such as `\"mid:l1\"` (the\nmiddle of line `l1`, whose direction the edge then takes unless `direction` or `line` is\ngiven)."
    },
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
    "corner": {
      "$ref": "#/$defs/Point2",
      "description": "A corner of the opposite edge, in mm. Its distance from the first edge is the width; its\noffset along the first edge is half the edge's length."
    },
    "direction": {
      "$ref": "#/$defs/Direction2",
      "description": "The direction the first edge runs, `[dx, dy]`, any length but not zero. Wins over `line`."
    },
    "line": {
      "default": null,
      "description": "A line the first edge runs parallel to, by id. Used when `direction` is not given. One of\n`direction`, `line` or a `\"mid:<line>\"` anchor is needed.",
      "type": [
        "string",
        "null"
      ]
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
    "anchor",
    "corner"
  ],
  "title": "RectEdgeCenterParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.rectangle.edge\_center\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | The ids of the constraints added: horizontal and vertical sides (perpendicular and parallel ones for a turned rectangle), the anchor held at the middle of the first edge, and a coincident for a corner that landed on an existing point. |  |
| ` corners ` | [` EdgeCenterRectCorners `](#output-json-schema-type-edgecenterrectcorners) | Yes | The corners, named from the first edge. |  |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the four sides: the first edge, then on round the rectangle. |  |
| ` sides ` | [` EdgeCenterRectSides `](#output-json-schema-type-edgecenterrectsides) | Yes | The sides, named from the first edge. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`. |  |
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


#### Output JSON Schema type EdgeCenterRectCorners

` object `

An edge-centre rectangle's corners, as point ids, named from the first edge.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchor_end ` | ` string \| null ` | Yes | The first edge's end. |  |
| ` anchor_start ` | ` string \| null ` | Yes | The first edge's start. |  |
| ` far_end ` | ` string \| null ` | Yes | The end of the opposite edge across from \`anchor\_end\`. |  |
| ` far_start ` | ` string \| null ` | Yes | The end of the opposite edge across from \`anchor\_start\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type EdgeCenterRectSides

` object `

An edge-centre rectangle's sides, as line ids. It may be turned at any angle, so they are named from the first edge, not by place.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchor ` | ` string \| null ` | Yes | The first edge, whose middle is the anchor. |  |
| ` far ` | ` string \| null ` | Yes | The edge opposite the first. |  |
| ` side_a ` | ` string \| null ` | Yes | The side from the first edge's end to the opposite edge. |  |
| ` side_b ` | ` string \| null ` | Yes | The side from the opposite edge back to the first edge's start. |  |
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
    "EdgeCenterRectCorners": {
      "description": "An edge-centre rectangle's corners, as point ids, named from the first edge.",
      "properties": {
        "anchor_end": {
          "description": "The first edge's end.",
          "type": [
            "string",
            "null"
          ]
        },
        "anchor_start": {
          "description": "The first edge's start.",
          "type": [
            "string",
            "null"
          ]
        },
        "far_end": {
          "description": "The end of the opposite edge across from `anchor_end`.",
          "type": [
            "string",
            "null"
          ]
        },
        "far_start": {
          "description": "The end of the opposite edge across from `anchor_start`.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "anchor_start",
        "anchor_end",
        "far_end",
        "far_start"
      ],
      "type": "object"
    },
    "EdgeCenterRectSides": {
      "description": "An edge-centre rectangle's sides, as line ids. It may be turned at any angle, so they are\nnamed from the first edge, not by place.",
      "properties": {
        "anchor": {
          "description": "The first edge, whose middle is the anchor.",
          "type": [
            "string",
            "null"
          ]
        },
        "far": {
          "description": "The edge opposite the first.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "side_a": {
          "description": "The side from the first edge's end to the opposite edge.",
          "type": [
            "string",
            "null"
          ]
        },
        "side_b": {
          "description": "The side from the opposite edge back to the first edge's start.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "anchor",
        "side_a",
        "far",
        "side_b"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.rectangle.edge_center` returns.",
  "properties": {
    "constraints": {
      "description": "The ids of the constraints added: horizontal and vertical sides (perpendicular and parallel\nones for a turned rectangle), the anchor held at the middle of the first edge, and a\ncoincident for a corner that landed on an existing point.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "corners": {
      "$ref": "#/$defs/EdgeCenterRectCorners",
      "description": "The corners, named from the first edge."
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
      "description": "The ids of the four sides: the first edge, then on round the rectangle.",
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
    "sides": {
      "$ref": "#/$defs/EdgeCenterRectSides",
      "description": "The sides, named from the first edge."
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "curves",
    "constraints",
    "sketch",
    "sides",
    "corners"
  ],
  "title": "EdgeCenterRectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
anchor: [x,y], a point id or "mid:<line>" (the midpoint of one edge); corner: [x,y] (a corner of the opposite edge); orientation of the anchored edge, one of direction: [dx,dy] | line: curve id (parallel to it) | none when anchor is "mid:<line>" (that line's direction); construction?: bool. The rectangle extends from the anchor toward the corner: its width is the corner's distance from the anchored edge, its half-length the corner's offset along the edge. Returns sides {anchor, side_a, far, side_b} (line ids) and corners {anchor_start, anchor_end, far_end, far_start} (point ids); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; connect?: bool (default true: a new point landing exactly on an existing point, the origin too, is joined to it: merged into it when neither point is special (the origin, linked, fixed, placed by or named in expressions, owned by a pattern or offset), otherwise made coincident with it; a point placed by expressions is not joined; `sketch.point` with an `id` keeps its point and makes it coincident). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "rect_edge_center",
  "id": "sketch.rectangle.edge_center",
  "label": "Edge Center Rectangle",
  "panel": "CREATE",
  "params": "anchor: [x,y], a point id or \"mid:<line>\" (the midpoint of one edge); corner: [x,y] (a corner of the opposite edge); orientation of the anchored edge, one of direction: [dx,dy] | line: curve id (parallel to it) | none when anchor is \"mid:<line>\" (that line's direction); construction?: bool. The rectangle extends from the anchor toward the corner: its width is the corner's distance from the anchored edge, its half-length the corner's offset along the edge. Returns sides {anchor, side_a, far, side_b} (line ids) and corners {anchor_start, anchor_end, far_end, far_start} (point ids); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; connect?: bool (default true: a new point landing exactly on an existing point, the origin too, is joined to it: merged into it when neither point is special (the origin, linked, fixed, placed by or named in expressions, owned by a pattern or offset), otherwise made coincident with it; a point placed by expressions is not joined; `sketch.point` with an `id` keeps its point and makes it coincident). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Edge Center Rectangle",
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
| 0.54.1 | metadata changed | unchanged |
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
