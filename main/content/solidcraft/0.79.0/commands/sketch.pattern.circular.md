{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.pattern.circular",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.pattern.circular.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.pattern.circular.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.pattern.circular.json)

## Input JSON Schema

Make copies of sketch curves and points evenly round a centre, as an associative pattern: the copies follow the originals, and the pattern keeps its own constraints. The quantity includes the original. With \`pattern\`, edit the pattern that id names instead of making a new one: keys left out keep their values, surviving instance ids are kept, and the pattern's type cannot change. A changed \`entities\` list rebuilds every copy with fresh ids. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` alignment ` | ` string ` | No | Where the original stands among the copies: \`left\`, \`center\` or \`right\`. Center balances the copies round it. Default: right. | enum: ` ["left", "center", "right"] ` |
| ` angle ` | ` number ` \| ` string ` | No | The total angle, in degrees: a number or an expression, nonzero and at most 360 in size. A full turn spaces the copies angle/count apart; a partial one angle/(count-1). Default: 360. |  |
| ` center ` | [` SketchPointOrId `](#input-json-schema-type-sketchpointorid) | No | The centre: a point \[x, y\] in mm (it makes a point you can constrain) or an existing point's id. Left out only with \`pattern\`. |  |
| ` count ` | ` number ` \| ` string ` | No | How many, the original included: a whole number from 1 to 500 (1 keeps the original alone, with no copy) or a unitless expression that works out to a whole number from 2 to 500 (kept as an expression). Left out only with \`pattern\`. |  |
| ` entities ` | [` StringList `](#input-json-schema-type-stringlist) | No | The curves, points or closed sketch groups to copy, by id (one id is taken as a list of one). Left out only with \`pattern\`. |  |
| ` pattern ` | ` string \| null ` | No | The id of an existing circular pattern to edit instead of making a new one. | default: ` null ` |
| ` reversed ` | ` boolean ` | No | Flip the direction, and the extra side for an even total with \`center\`. Default: false. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` angle `

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

### Structure: ` count `

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SketchPointOrId

[` Point2 `](#input-json-schema-type-point2) \| ` string `

A point of the sketch: \[x, y\] or \{"x", "y"\} in mm, or the id of an existing point.

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` string `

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
    "SketchPointOrId": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "type": "string"
        }
      ],
      "description": "A point of the sketch: [x, y] or {\"x\", \"y\"} in mm, or the id of an existing point."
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
  "anyOf": [
    {
      "required": [
        "pattern"
      ]
    },
    {
      "required": [
        "entities",
        "center",
        "count"
      ]
    }
  ],
  "description": "Make copies of sketch curves and points evenly round a centre, as an associative pattern: the\ncopies follow the originals, and the pattern keeps its own constraints. The quantity includes\nthe original. With `pattern`, edit the pattern that id names instead of making a new one:\nkeys left out keep their values, surviving instance ids are kept, and the pattern's type\ncannot change. A changed `entities` list rebuilds every copy with fresh ids. One undo step.",
  "properties": {
    "alignment": {
      "description": "Where the original stands among the copies: `left`, `center` or `right`. Center\nbalances the copies round it. Default: right.",
      "enum": [
        "left",
        "center",
        "right"
      ],
      "type": "string"
    },
    "angle": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "type": "string"
        }
      ],
      "description": "The total angle, in degrees: a number or an expression, nonzero and at most 360 in size.\nA full turn spaces the copies angle/count apart; a partial one angle/(count-1). Default:\n360."
    },
    "center": {
      "$ref": "#/$defs/SketchPointOrId",
      "description": "The centre: a point [x, y] in mm (it makes a point you can constrain) or an existing\npoint's id. Left out only with `pattern`."
    },
    "count": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "type": "string"
        }
      ],
      "description": "How many, the original included: a whole number from 1 to 500 (1 keeps the original alone,\nwith no copy) or a unitless expression that works out to a whole number from 2 to 500 (kept\nas an expression). Left out only with `pattern`."
    },
    "entities": {
      "$ref": "#/$defs/StringList",
      "description": "The curves, points or closed sketch groups to copy, by id (one id is taken as a list of\none). Left out only with `pattern`."
    },
    "pattern": {
      "default": null,
      "description": "The id of an existing circular pattern to edit instead of making a new one.",
      "type": [
        "string",
        "null"
      ]
    },
    "reversed": {
      "description": "Flip the direction, and the extra side for an even total with `center`. Default: false.",
      "type": "boolean"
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
  "title": "CircularPatternParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the \`sketch.pattern.\*\` commands return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | ` string \| null ` | Yes | A circular pattern's centre point id; \`null\` for a rectangular one. |  |
| ` constraints ` | ` array ` of (` string `) | Yes | The constraints of every instance. |  |
| ` curves ` | ` array ` of (` string `) | Yes | The curves of every instance. |  |
| ` dimensions ` | ` array ` of (` string `) | Yes | A rectangular pattern's spacing dimensions, one for each direction set by count and spacing with a copy along it: \`sketch.toggle\_driven\` lets other constraints set it. |  |
| ` pattern ` | ` string ` | Yes | The pattern's id: give it as \`pattern\` to edit it. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` groups ` | ` array ` of (` string `) | No | The copy sketch groups created when patterning closed sketch groups. Left out when none. |  |
| ` lost_with_copies ` | ` array ` of ([` LostWithCopy `](#output-json-schema-type-lostwithcopy)) | No | The constraints and dimensions that were on copies the edited pattern no longer makes: they went with those copies. Left out when there is none. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` created `

- ` anyOf 1 ` — [` Created `](#output-json-schema-type-created)
- ` anyOf 2 ` — ` null `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` dimensions `

- ` Array item ` — ` string `

### Structure: ` groups `

- ` Array item ` — ` string `

### Structure: ` lost_with_copies `

- ` Array item ` — [` LostWithCopy `](#output-json-schema-type-lostwithcopy)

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


#### Output JSON Schema type LostWithCopy

` object `

A constraint or dimension that went with a sketch pattern's copy.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | ` string ` | Yes | Its id. |  |
| ` type ` | ` string ` | Yes | What it was, such as \`Coincident\` or \`LinearDimension\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` sketch ` | ` string \| null ` | No | The name of the sketch it was in; left out for the sketch being edited. |  |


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
    "LostWithCopy": {
      "description": "A constraint or dimension that went with a sketch pattern's copy.",
      "properties": {
        "constraint": {
          "description": "Its id.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "sketch": {
          "description": "The name of the sketch it was in; left out for the sketch being edited.",
          "type": [
            "string",
            "null"
          ]
        },
        "type": {
          "description": "What it was, such as `Coincident` or `LinearDimension`.",
          "type": "string"
        }
      },
      "required": [
        "constraint",
        "type"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the `sketch.pattern.*` commands return.",
  "properties": {
    "center": {
      "description": "A circular pattern's centre point id; `null` for a rectangular one.",
      "type": [
        "string",
        "null"
      ]
    },
    "constraints": {
      "description": "The constraints of every instance.",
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
      "description": "The curves of every instance.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "dimensions": {
      "description": "A rectangular pattern's spacing dimensions, one for each direction set by count and\nspacing with a copy along it: `sketch.toggle_driven` lets other constraints set it.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "groups": {
      "description": "The copy sketch groups created when patterning closed sketch groups. Left out when none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "lost_with_copies": {
      "description": "The constraints and dimensions that were on copies the edited pattern no longer makes: they\nwent with those copies. Left out when there is none.",
      "items": {
        "$ref": "#/$defs/LostWithCopy"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "pattern": {
      "description": "The pattern's id: give it as `pattern` to edit it.",
      "type": "string"
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "pattern",
    "center",
    "curves",
    "constraints",
    "dimensions",
    "sketch"
  ],
  "title": "PatternResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
entities: [ids], center: [x,y] or point ref, count: a whole number 1…500 (1 keeps the original alone, no copy) or a unitless expression that works out to a whole number 2…500 (retained through edits), angle?: total deg, number or expression (default 360); alignment?: left|center|right (default right); reversed?: bool (default false). Quantity includes the original. Center balances copies around it; reversed flips the direction and extra side for even totals. Partial arcs span angle with angle/(count-1) spacing; full turns use angle/count. Adds associative pattern constraints; a coordinate center creates a constrainable point. Returns pattern and center ids. pattern?: existing pattern id to edit (omitted values retained; surviving instance ids retained); lost_with_copies?: [{constraint, type}], the constraints and dimensions that were on copies an edit no longer makes; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "sketch_circ_pattern",
  "id": "sketch.pattern.circular",
  "label": "Circular Pattern",
  "panel": "PATTERN",
  "params": "entities: [ids], center: [x,y] or point ref, count: a whole number 1…500 (1 keeps the original alone, no copy) or a unitless expression that works out to a whole number 2…500 (retained through edits), angle?: total deg, number or expression (default 360); alignment?: left|center|right (default right); reversed?: bool (default false). Quantity includes the original. Center balances copies around it; reversed flips the direction and extra side for even totals. Partial arcs span angle with angle/(count-1) spacing; full turns use angle/count. Adds associative pattern constraints; a coordinate center creates a constrainable point. Returns pattern and center ids. pattern?: existing pattern id to edit (omitted values retained; surviving instance ids retained); lost_with_copies?: [{constraint, type}], the constraints and dimensions that were on copies an edit no longer makes; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Pattern",
      "in_menu": false,
      "label": "Circular",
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
| 0.76.0 | unchanged | input: modified, output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | output: modified |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
