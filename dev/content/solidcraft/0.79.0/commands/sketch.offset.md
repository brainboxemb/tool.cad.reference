{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.offset",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.offset.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.offset.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.offset.json)

## Input JSON Schema

Offset a chain of sketch curves by a distance, as new curves driven by one dimension (a parameter, \`param\`). The chain is the connected curves through the ones picked (\`chain\`). A corner is trimmed back to the crossing when the offset runs past it, and extended until the offset curves intersect when the corner falls short. Each side is its own offset association, listed in the reply's \`sides\`. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | [` StringList `](#input-json-schema-type-stringlist) | Yes | The curves to offset, 1 to 2000 ids (one id is taken as a list of one), in at most 500 separate chains. |  |
| ` distance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | The distance: a number in mm or a length expression (it creates an editable dimension). Positive is left of the chain, or toward \`side\`; negative is the other way. |  |
| ` chain ` | ` boolean \| null ` | No | Offset the whole connected chain, ends that only coincide included. Default: true. | default: ` null ` |
| ` construction ` | ` boolean \| null ` | No | Make the offset curves construction geometry, which is not part of a profile. Default: false. | default: ` null ` |
| ` direction ` | ` string \| null ` | No | \`one\_side\` (the default) or \`symmetric\` (the same distance each way; no \`side\`). Read without regard to case. Text that is not one of these, and \`negative\`, \`reverse\` and \`flip\`, which mean nothing here, are refused; a value that is not text is ignored. | default: ` null ` |
| ` distance2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | No | An independent distance the other way, as for \`solid.extrude\`: a number in mm or a positive length expression. Not with \`symmetric\`. |  |
| ` flip ` | ` boolean \| null ` | No | Reverse the primary side. Default: false. | default: ` null ` |
| ` free_ends ` | ` boolean \| null ` | No | Let both ends of an open offset of lines and arcs slide along the offset without changing its distance. Default: false. | default: ` null ` |
| ` instances ` | ` number ` \| ` string ` \| ` null ` | No | How many offsets stand one behind the other, 1 to 100 (a whole number or a unitless expression). Each instance after the first offsets the one before it by the same distance again. Default: 1. | default: ` null ` |
| ` param ` | ` string \| null ` | No | The name of the parameter that holds \`distance\` and drives the offset. Default: a generated name. | default: ` null ` |
| ` param2 ` | ` string \| null ` | No | The name of the parameter that holds \`distance2\`, which it needs. Default: a generated name. | default: ` null ` |
| ` side ` | [` Point2 `](#input-json-schema-type-point2) \| ` null ` | No | A point on the side to offset toward, in mm. Not with \`symmetric\`. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |
| ` symmetric ` | ` boolean \| null ` | No | The same distance each way, as \`direction: symmetric\` does; read unless \`direction\` is \`symmetric\`. Default: false. | default: ` null ` |


### Structure: ` instances `

- ` anyOf 1 ` — ` number `: minimum: ` 1 `; maximum: ` 100 `
- ` anyOf 2 ` — ` string `
- ` anyOf 3 ` — ` null `

### Structure: ` side `

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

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

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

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
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Offset a chain of sketch curves by a distance, as new curves driven by one dimension (a\nparameter, `param`). The chain is the connected curves through the ones picked (`chain`).\nA corner is trimmed back to the crossing when the offset runs past it, and extended until the\noffset curves intersect when the corner falls short. Each side is its own offset association,\nlisted in the reply's `sides`. One undo step.",
  "properties": {
    "chain": {
      "default": null,
      "description": "Offset the whole connected chain, ends that only coincide included. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "construction": {
      "default": null,
      "description": "Make the offset curves construction geometry, which is not part of a profile. Default:\nfalse.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "curves": {
      "$ref": "#/$defs/StringList",
      "description": "The curves to offset, 1 to 2000 ids (one id is taken as a list of one), in at most 500\nseparate chains."
    },
    "direction": {
      "default": null,
      "description": "`one_side` (the default) or `symmetric` (the same distance each way; no `side`). Read\nwithout regard to case. Text that is not one of these, and `negative`, `reverse` and\n`flip`, which mean nothing here, are refused; a value that is not text is ignored.",
      "type": [
        "string",
        "null"
      ]
    },
    "distance": {
      "$ref": "#/$defs/LengthExpr",
      "description": "The distance: a number in mm or a length expression (it creates an editable dimension).\nPositive is left of the chain, or toward `side`; negative is the other way."
    },
    "distance2": {
      "$ref": "#/$defs/LengthExpr",
      "description": "An independent distance the other way, as for `solid.extrude`: a number in mm or a\npositive length expression. Not with `symmetric`."
    },
    "flip": {
      "default": null,
      "description": "Reverse the primary side. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "free_ends": {
      "default": null,
      "description": "Let both ends of an open offset of lines and arcs slide along the offset\nwithout changing its distance. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "instances": {
      "anyOf": [
        {
          "maximum": 100,
          "minimum": 1,
          "type": "number"
        },
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "How many offsets stand one behind the other, 1 to 100 (a whole number or a unitless\nexpression). Each instance after the first offsets the one before it by the same\ndistance again. Default: 1."
    },
    "param": {
      "default": null,
      "description": "The name of the parameter that holds `distance` and drives the offset. Default: a\ngenerated name.",
      "type": [
        "string",
        "null"
      ]
    },
    "param2": {
      "default": null,
      "description": "The name of the parameter that holds `distance2`, which it needs. Default: a generated\nname.",
      "type": [
        "string",
        "null"
      ]
    },
    "side": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point on the side to offset toward, in mm. Not with `symmetric`."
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
    "symmetric": {
      "default": null,
      "description": "The same distance each way, as `direction: symmetric` does; read unless `direction` is\n`symmetric`. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "curves",
    "distance"
  ],
  "title": "OffsetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.offset\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | Every constraint it added. |  |
| ` curves ` | ` array ` of (` string `) | Yes | Every curve the offset made, side by side and instance by instance. |  |
| ` instances ` | ` integer ` | Yes | How many instances were made. | minimum: ` 0 `; format: ` "uint" ` |
| ` param ` | ` string \| null ` | Yes | The parameter that drives the primary distance; \`null\` when the offset made no distance of its own. |  |
| ` sides ` | ` array ` of ([` OffsetSide `](#output-json-schema-type-offsetside)) | Yes | Each side of each instance. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` association ` | ` string \| null ` | No | The offset association, when the offset made one side only and has one; with two sides or several instances each side of \`sides\` has its own. |  |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param2 ` | ` string \| null ` | No | The parameter that drives \`distance2\`, when it was given and drives something. |  |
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

### Structure: ` sides `

- ` Array item ` — [` OffsetSide `](#output-json-schema-type-offsetside)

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


#### Output JSON Schema type OffsetSide

` object `

One side of an offset.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The curves it made. |  |
| ` distance ` | ` number ` | Yes | The signed distance of this side, in mm. | format: ` "double" ` |
| ` instance ` | ` integer ` | Yes | Which instance it belongs to, counting from 1. | minimum: ` 0 `; format: ` "uint" ` |
| ` param ` | ` string \| null ` | Yes | The parameter that drives it; \`null\` when this side has no distance of its own. |  |
| ` association ` | ` string \| null ` | No | Its offset association, when the boundary has one. |  |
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
    "OffsetSide": {
      "description": "One side of an offset.",
      "properties": {
        "association": {
          "description": "Its offset association, when the boundary has one.",
          "type": [
            "string",
            "null"
          ]
        },
        "curves": {
          "description": "The curves it made.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "distance": {
          "description": "The signed distance of this side, in mm.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "instance": {
          "description": "Which instance it belongs to, counting from 1.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "param": {
          "description": "The parameter that drives it; `null` when this side has no distance of its own.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "distance",
        "curves",
        "param",
        "instance"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.offset` returns.",
  "properties": {
    "association": {
      "description": "The offset association, when the offset made one side only and has one; with two sides\nor several instances each side of `sides` has its own.",
      "type": [
        "string",
        "null"
      ]
    },
    "constraints": {
      "description": "Every constraint it added.",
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
      "description": "Every curve the offset made, side by side and instance by instance.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "instances": {
      "description": "How many instances were made.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "param": {
      "description": "The parameter that drives the primary distance; `null` when the offset made no\ndistance of its own.",
      "type": [
        "string",
        "null"
      ]
    },
    "param2": {
      "description": "The parameter that drives `distance2`, when it was given and drives something.",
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
      "description": "Each side of each instance.",
      "items": {
        "$ref": "#/$defs/OffsetSide"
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
    "sketch",
    "sides",
    "param",
    "instances"
  ],
  "title": "OffsetResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
curves: [ids], distance: number in mm or length expression (creates an editable dimension; positive = left of the chain, or toward `side`), side?: [x,y], chain?: bool (default true: the connected chain, including ends that only coincide). A corner is trimmed back to the crossing when the offset runs past it, and extended until the offset curves intersect when the corner falls short; direction?: one_side|symmetric (default one_side) or symmetric?: bool (the same distance each way; no `side`, whose job it takes over), distance2?: positive length expression (Two Sides: an independent distance the other way, as for `solid.extrude`). Each side is its own offset association, listed in `sides`; flip?: bool reverses the primary side; `param`/`param2` name the driving dimensions; instances?: whole number or unitless expression, 1…100 (default 1): each instance after the first offsets the instance before it by the same distance again, so instance n stands n distances from the curves picked. Every instance of a side is driven by that side's own dimension, and each entry of `sides` names its `instance`; an instance the shape cannot take refuses the whole command; free_ends?: bool (default false): let the ends of an open line or arc chain slide along the offset while keeping its distance; construction?: bool (default false): the offset curves are construction geometry; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "offset",
  "id": "sketch.offset",
  "label": "Offset",
  "panel": "MODIFY",
  "params": "curves: [ids], distance: number in mm or length expression (creates an editable dimension; positive = left of the chain, or toward `side`), side?: [x,y], chain?: bool (default true: the connected chain, including ends that only coincide). A corner is trimmed back to the crossing when the offset runs past it, and extended until the offset curves intersect when the corner falls short; direction?: one_side|symmetric (default one_side) or symmetric?: bool (the same distance each way; no `side`, whose job it takes over), distance2?: positive length expression (Two Sides: an independent distance the other way, as for `solid.extrude`). Each side is its own offset association, listed in `sides`; flip?: bool reverses the primary side; `param`/`param2` name the driving dimensions; instances?: whole number or unitless expression, 1…100 (default 1): each instance after the first offsets the instance before it by the same distance again, so instance n stands n distances from the curves picked. Every instance of a side is driven by that side's own dimension, and each entry of `sides` names its `instance`; an instance the shape cannot take refuses the whole command; free_ends?: bool (default false): let the ends of an open line or arc chain slide along the offset while keeping its distance; construction?: bool (default false): the offset curves are construction geometry; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Modify",
      "in_menu": false,
      "label": "Offset",
      "tab": "Sketch"
    }
  ],
  "shortcut": "O",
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
| 0.74.0 | unchanged | input: modified |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | metadata changed | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
