{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.pattern.rectangular",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.pattern.rectangular.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.pattern.rectangular.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.pattern.rectangular.json)

## Input JSON Schema

Make copies of sketch curves and points in a grid, as an associative pattern: one row along \`direction\` (or \`dir\`) and, with \`count2\`, more rows along \`direction2\` (or \`dir2\`). The copies follow the originals, and the pattern keeps its own constraints. Quantities include the original, at most 500 copies in all; a negative spacing reverses its direction. With \`pattern\`, edit the pattern that id names instead of making a new one: keys left out keep their values, surviving instance ids are kept, and the pattern's type cannot change. A changed \`entities\` list rebuilds every copy with fresh ids. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` alignment ` | ` string ` | No | Where the original stands along the first direction: \`left\`, \`center\` or \`right\`. Default: right. | enum: ` ["left", "center", "right"] ` |
| ` alignment2 ` | ` string ` | No | The same along the second direction. Default: right. | enum: ` ["left", "center", "right"] ` |
| ` copy_at_end1 ` | ` boolean ` | No | With \`spacing\_extent\`: one more copy exactly at the extent's end when the spacing doesn't divide it, so only the last gap is shorter. Default: false. |  |
| ` copy_at_end2 ` | ` boolean ` | No | With \`spacing\_extent\`: one more copy exactly at the extent's end when the spacing doesn't divide it, so only the last gap is shorter. Default: false. |  |
| ` count ` | ` number ` \| ` string ` | No | How many along the first direction, the original included: a whole number from 1 to 500 or a unitless expression. Left out only with \`pattern\`, or when \`distance1\` works it out. |  |
| ` count2 ` | ` number ` \| ` string ` | No | How many along the second direction, a whole number from 1 to 500 or a unitless expression. Default: 1. |  |
| ` dir ` | [` Direction2 `](#input-json-schema-type-direction2) | No | The first direction as a vector \[x, y\] (finite, not zero; it is normalised). Default: sketch x. |  |
| ` dir2 ` | [` Direction2 `](#input-json-schema-type-direction2) \| ` null ` | No | The second direction as a vector \[x, y\]. Default: perpendicular to the first. |  |
| ` direction ` | ` string \| null ` | No | A sketch line the first direction follows (a live reference), by id. | default: ` null ` |
| ` direction2 ` | ` string \| null ` | No | A sketch line the second direction follows (a live reference), by id. | default: ` null ` |
| ` distance1 ` | ` string ` | No | What sets the copies along the first direction, as a solid Rectangular Pattern's distance type does: \`count\_spacing\` (\`count\` and \`spacing\`), \`count\_extent\` (\`count\` copies spread evenly over \`extent1\`), \`spacing\_extent\` (as many copies \`spacing\` apart as fit in \`extent1\`) or \`count\_list\` (\`count\` copies with the gaps of \`spacing\_list1\`). The count or spacing a type works out is not read. Default: count\_spacing. | enum: ` ["count_spacing", "count_extent", "spacing_extent", "count_list"] ` |
| ` distance2 ` | ` string ` | No | What sets the copies along the second direction, as a solid Rectangular Pattern's distance type does: \`count\_spacing\` (\`count2\` and \`spacing2\`), \`count\_extent\` (\`count2\` copies spread evenly over \`extent2\`), \`spacing\_extent\` (as many copies \`spacing2\` apart as fit in \`extent2\`) or \`count\_list\` (\`count2\` copies with the gaps of \`spacing\_list2\`). The count or spacing a type works out is not read. Default: count\_spacing. | enum: ` ["count_spacing", "count_extent", "spacing_extent", "count_list"] ` |
| ` entities ` | [` StringList `](#input-json-schema-type-stringlist) | No | The curves, points or closed sketch groups to copy, by id (one id is taken as a list of one). Left out only with \`pattern\`. |  |
| ` extent1 ` | ` number ` \| ` string ` | No | The distance from the original to the last copy along the first direction, in mm: a number or a length expression, greater than zero. Needed by \`count\_extent\` and \`spacing\_extent\`. |  |
| ` extent2 ` | ` number ` \| ` string ` | No | The distance from the original to the last copy along the second direction, in mm: a number or a length expression, greater than zero. Needed by \`count\_extent\` and \`spacing\_extent\`. |  |
| ` pattern ` | ` string \| null ` | No | The id of an existing rectangular pattern to edit instead of making a new one. | default: ` null ` |
| ` reversed ` | ` boolean ` | No | Reverse the placement along the first direction, and the extra side of an even total with \`center\`. Default: false. |  |
| ` reversed2 ` | ` boolean ` | No | The same along the second direction. Default: false. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |
| ` spacing ` | ` number ` \| ` string ` | No | The distance between copies along the first direction, in mm: a number or a length expression. Left out only with \`pattern\`, or when \`distance1\` works it out. |  |
| ` spacing2 ` | ` number ` \| ` string ` | No | The distance between copies along the second direction, in mm. Default: \`spacing\`. |  |
| ` spacing_list1 ` | ` array ` of (` number ` \| ` string `) | No | The gaps between neighbours along the first direction for \`count\_list\`, each in mm (a number or a length expression, greater than zero), used in turn and from the start again. | minItems: ` 1 `; maxItems: ` 500 ` |
| ` spacing_list2 ` | ` array ` of (` number ` \| ` string `) | No | The gaps between neighbours along the second direction for \`count\_list\`, each in mm (a number or a length expression, greater than zero), used in turn and from the start again. | minItems: ` 1 `; maxItems: ` 500 ` |


### Structure: ` count `

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

### Structure: ` count2 `

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

### Structure: ` dir2 `

- ` anyOf 1 ` — [` Direction2 `](#input-json-schema-type-direction2)
- ` anyOf 2 ` — ` null `

### Structure: ` extent1 `

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

### Structure: ` extent2 `

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Structure: ` spacing `

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

### Structure: ` spacing2 `

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

### Structure: ` spacing_list1 `

- ` Array item ` — ` number ` \| ` string `
    - ` anyOf 1 ` — ` number `: exclusiveMinimum: ` 0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` anyOf 2 ` — ` string `

### Structure: ` spacing_list2 `

- ` Array item ` — ` number ` \| ` string `
    - ` anyOf 1 ` — ` number `: exclusiveMinimum: ` 0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` anyOf 2 ` — ` string `

### Referenced types

#### Input JSON Schema type Direction2

` array ` of (` number `) \| ` object `

A direction in the sketch: \[x, y\] or \{"x", "y"\}. Only which way it points counts, so it has no unit.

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
        "count",
        "spacing"
      ]
    },
    {
      "required": [
        "entities",
        "count",
        "distance1",
        "extent1"
      ]
    },
    {
      "required": [
        "entities",
        "spacing",
        "distance1",
        "extent1"
      ]
    },
    {
      "required": [
        "entities",
        "count",
        "distance1",
        "spacing_list1"
      ]
    }
  ],
  "description": "Make copies of sketch curves and points in a grid, as an associative pattern: one row along\n`direction` (or `dir`) and, with `count2`, more rows along `direction2` (or `dir2`). The\ncopies follow the originals, and the pattern keeps its own constraints. Quantities include the\noriginal, at most 500 copies in all; a negative spacing reverses its direction. With\n`pattern`, edit the pattern that id names instead of making a new one: keys left out keep\ntheir values, surviving instance ids are kept, and the pattern's type cannot change. A changed\n`entities` list rebuilds every copy with fresh ids. One undo step.",
  "properties": {
    "alignment": {
      "description": "Where the original stands along the first direction: `left`, `center` or `right`.\nDefault: right.",
      "enum": [
        "left",
        "center",
        "right"
      ],
      "type": "string"
    },
    "alignment2": {
      "description": "The same along the second direction. Default: right.",
      "enum": [
        "left",
        "center",
        "right"
      ],
      "type": "string"
    },
    "copy_at_end1": {
      "description": "With `spacing_extent`: one more copy exactly at the extent's end when the spacing doesn't\ndivide it, so only the last gap is shorter. Default: false.",
      "type": "boolean"
    },
    "copy_at_end2": {
      "description": "With `spacing_extent`: one more copy exactly at the extent's end when the spacing doesn't\ndivide it, so only the last gap is shorter. Default: false.",
      "type": "boolean"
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
      "description": "How many along the first direction, the original included: a whole number from 1 to 500\nor a unitless expression. Left out only with `pattern`, or when `distance1` works it out."
    },
    "count2": {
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
      "description": "How many along the second direction, a whole number from 1 to 500 or a unitless\nexpression. Default: 1."
    },
    "dir": {
      "$ref": "#/$defs/Direction2",
      "description": "The first direction as a vector [x, y] (finite, not zero; it is normalised). Default:\nsketch x."
    },
    "dir2": {
      "anyOf": [
        {
          "$ref": "#/$defs/Direction2"
        },
        {
          "type": "null"
        }
      ],
      "description": "The second direction as a vector [x, y]. Default: perpendicular to the first."
    },
    "direction": {
      "default": null,
      "description": "A sketch line the first direction follows (a live reference), by id.",
      "type": [
        "string",
        "null"
      ]
    },
    "direction2": {
      "default": null,
      "description": "A sketch line the second direction follows (a live reference), by id.",
      "type": [
        "string",
        "null"
      ]
    },
    "distance1": {
      "description": "What sets the copies along the first direction, as a solid Rectangular Pattern's\ndistance type does: `count_spacing` (`count` and `spacing`), `count_extent` (`count` copies\nspread evenly over `extent1`), `spacing_extent` (as many copies `spacing` apart as fit in\n`extent1`) or `count_list` (`count` copies with the gaps of `spacing_list1`). The count\nor spacing a type works out is not read. Default: count_spacing.",
      "enum": [
        "count_spacing",
        "count_extent",
        "spacing_extent",
        "count_list"
      ],
      "type": "string"
    },
    "distance2": {
      "description": "What sets the copies along the second direction, as a solid Rectangular Pattern's\ndistance type does: `count_spacing` (`count2` and `spacing2`), `count_extent` (`count2` copies\nspread evenly over `extent2`), `spacing_extent` (as many copies `spacing2` apart as fit in\n`extent2`) or `count_list` (`count2` copies with the gaps of `spacing_list2`). The count\nor spacing a type works out is not read. Default: count_spacing.",
      "enum": [
        "count_spacing",
        "count_extent",
        "spacing_extent",
        "count_list"
      ],
      "type": "string"
    },
    "entities": {
      "$ref": "#/$defs/StringList",
      "description": "The curves, points or closed sketch groups to copy, by id (one id is taken as a list of\none). Left out only with `pattern`."
    },
    "extent1": {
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
      "description": "The distance from the original to the last copy along the first direction, in mm: a number\nor a length expression, greater than zero. Needed by `count_extent` and `spacing_extent`."
    },
    "extent2": {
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
      "description": "The distance from the original to the last copy along the second direction, in mm: a number\nor a length expression, greater than zero. Needed by `count_extent` and `spacing_extent`."
    },
    "pattern": {
      "default": null,
      "description": "The id of an existing rectangular pattern to edit instead of making a new one.",
      "type": [
        "string",
        "null"
      ]
    },
    "reversed": {
      "description": "Reverse the placement along the first direction, and the extra side of an even total with\n`center`. Default: false.",
      "type": "boolean"
    },
    "reversed2": {
      "description": "The same along the second direction. Default: false.",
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
    },
    "spacing": {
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
      "description": "The distance between copies along the first direction, in mm: a number or a length\nexpression. Left out only with `pattern`, or when `distance1` works it out."
    },
    "spacing2": {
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
      "description": "The distance between copies along the second direction, in mm. Default: `spacing`."
    },
    "spacing_list1": {
      "description": "The gaps between neighbours along the first direction for `count_list`, each in mm (a\nnumber or a length expression, greater than zero), used in turn and from the start again.",
      "items": {
        "anyOf": [
          {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": 0,
            "type": "number"
          },
          {
            "type": "string"
          }
        ]
      },
      "maxItems": 500,
      "minItems": 1,
      "type": "array"
    },
    "spacing_list2": {
      "description": "The gaps between neighbours along the second direction for `count_list`, each in mm (a\nnumber or a length expression, greater than zero), used in turn and from the start again.",
      "items": {
        "anyOf": [
          {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": 0,
            "type": "number"
          },
          {
            "type": "string"
          }
        ]
      },
      "maxItems": 500,
      "minItems": 1,
      "type": "array"
    }
  },
  "title": "RectangularPatternParams",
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
entities: [ids], count, spacing; count2?, spacing2?; counts: positive integer numbers or expressions, at most 500 instances total; spacings: length numbers or expressions; direction?, direction2?: sketch line ids (live references); dir?, dir2?: [x,y] vectors (defaults: sketch x, perpendicular to direction 1); alignment?, alignment2?: left|center|right (default right). Signed spacings reverse each direction. reversed?, reversed2?: bool (default false); reverses placement and the extra side of even centered totals. distance1?, distance2?: count_spacing (default) | count_extent | spacing_extent | count_list, what sets each direction, as in solid.pattern.rectangular; extent1?, extent2?: original to last copy, a length number or expression above zero (count_extent spreads the count over it, spacing_extent fits as many spacings as it holds); spacing_list1?, spacing_list2?: [lengths] the gaps of count_list, used in turn; copy_at_end1?, copy_at_end2?: bool, with spacing_extent a last copy at the extent's end. A count or spacing the type works out is not read. Quantities include the original. Adds associative pattern constraints. Returns pattern id. pattern?: existing pattern id to edit (omitted values retained; surviving instance ids retained); lost_with_copies?: [{constraint, type}], the constraints and dimensions that were on copies an edit no longer makes; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "sketch_rect_pattern",
  "id": "sketch.pattern.rectangular",
  "label": "Rectangular Pattern",
  "panel": "PATTERN",
  "params": "entities: [ids], count, spacing; count2?, spacing2?; counts: positive integer numbers or expressions, at most 500 instances total; spacings: length numbers or expressions; direction?, direction2?: sketch line ids (live references); dir?, dir2?: [x,y] vectors (defaults: sketch x, perpendicular to direction 1); alignment?, alignment2?: left|center|right (default right). Signed spacings reverse each direction. reversed?, reversed2?: bool (default false); reverses placement and the extra side of even centered totals. distance1?, distance2?: count_spacing (default) | count_extent | spacing_extent | count_list, what sets each direction, as in solid.pattern.rectangular; extent1?, extent2?: original to last copy, a length number or expression above zero (count_extent spreads the count over it, spacing_extent fits as many spacings as it holds); spacing_list1?, spacing_list2?: [lengths] the gaps of count_list, used in turn; copy_at_end1?, copy_at_end2?: bool, with spacing_extent a last copy at the extent's end. A count or spacing the type works out is not read. Quantities include the original. Adds associative pattern constraints. Returns pattern id. pattern?: existing pattern id to edit (omitted values retained; surviving instance ids retained); lost_with_copies?: [{constraint, type}], the constraints and dimensions that were on copies an edit no longer makes; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Pattern",
      "in_menu": false,
      "label": "Rectangular",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | input: modified |
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
