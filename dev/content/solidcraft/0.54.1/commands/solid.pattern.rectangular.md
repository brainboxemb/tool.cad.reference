{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.54.1",
  "title": "solid.pattern.rectangular",
  "type": "reference",
  "url": "/solidcraft/0.54.1/commands/solid.pattern.rectangular.html"
}

[Registry JSON](../../../../solidcraft/0.54.1/commands/solid.pattern.rectangular.json) · [Exact engine.describe JSON](../../../../solidcraft/0.54.1/describe/solid.pattern.rectangular.json)

## Input JSON Schema

Copy features, bodies or components in a row, or a grid with a second direction. Give one of \`features\`, \`bodies\` or \`components\`. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dir1 ` | [` PatternDir `](#input-json-schema-type-patterndir) | Yes | The first direction. |  |
| ` alignment ` | ` string ` | No | Where the original sits along the first direction. Default: right, the original at the start. | enum: ` ["left", "center", "right"] ` |
| ` alignment2 ` | ` string ` | No | Where the original sits along the second direction. Default: right. | enum: ` ["left", "center", "right"] ` |
| ` bodies ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | The bodies to copy, by name. Used when \`components\` is left out or empty. |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_name_start ` | ` integer \| null ` | No | First copy index for \{i\}, default 1. | minimum: ` 0 `; format: ` "uint64" ` |
| ` body_name_template ` | ` string \| null ` | No | Copy name template: \{i\} is the copy index, \{j\} the body within a feature copy. Multiple new bodies per feature copy require \{j\}. Originals keep their names. |  |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` components ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | The components to place more of, by id or name. The reply then lists the new occurrences. |  |
| ` copy_at_end1 ` | ` boolean \| null ` | No | \`spacing\_extent\`: one more copy exactly at the extent's end when the spacing doesn't divide it, so only the last gap is shorter. Default false. | default: ` null ` |
| ` copy_at_end2 ` | ` boolean \| null ` | No | As \`copy\_at\_end1\`, along the second direction. | default: ` null ` |
| ` count1 ` | [` NumberExpr `](#input-json-schema-type-numberexpr) | No | How many along the first direction, the original included: a whole number or an expression that gives one. Not needed with \`spacing\_extent\`. |  |
| ` count2 ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | How many along the second direction, the original included. |  |
| ` dir2 ` | [` PatternDir `](#input-json-schema-type-patterndir) \| ` null ` | No | A second direction, for a grid. Default: none, a single row. |  |
| ` distance1 ` | [` PatternDistanceParam `](#input-json-schema-type-patterndistanceparam) \| ` null ` | No | What sets the first direction's copies: \`count\_spacing\` (the default: \`count1\` and \`spacing1\`), \`count\_extent\` (\`count1\` and \`extent1\`; the spacing is the extent divided by one less than the count) or \`spacing\_extent\` (\`spacing1\` and \`extent1\`; as many copies as fit, none past the extent's end) or \`count\_list\` (\`count1\` and \`spacing\_list1\`). |  |
| ` distance2 ` | [` PatternDistanceParam `](#input-json-schema-type-patterndistanceparam) \| ` null ` | No | What sets the second direction's copies, as \`distance1\`. |  |
| ` extent1 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The distance from the first copy to the last along the first direction, greater than zero, for \`count\_extent\` and \`spacing\_extent\`. |  |
| ` extent2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The extent along the second direction. |  |
| ` features ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | The features to copy, by name. Used when \`bodies\` and \`components\` are left out or empty. |  |
| ` join ` | ` boolean \| null ` | No | Join the bodies copied from and their copies where they touch or overlap, so a part patterned from one piece is one body at any count; copies that touch nothing stay bodies of their own (#21625). Default: false, every copy a body of its own. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` reversed ` | ` boolean ` | No | Flip the first direction; for an even count centred, selects the extra side. |  |
| ` reversed2 ` | ` boolean ` | No | Flip the second direction. |  |
| ` spacing1 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | No | The step between neighbours along the first direction. Not needed with \`count\_extent\`. |  |
| ` spacing2 ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The step between neighbours along the second direction. |  |
| ` spacing_list1 ` | ` array \| null ` | No | \`count\_list\`: the gaps between neighbours along the first direction, each greater than zero, used in turn and from the start again: \`\[10, 20, 30\]\` with a count of 5 puts the copies at 10, 30, 60 and 70. Centred, the list runs out from the original on both sides. |  |
| ` spacing_list2 ` | ` array \| null ` | No | As \`spacing\_list1\`, along the second direction. |  |


### Structure: ` bodies `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` components `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` count2 `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` dir2 `

- ` anyOf 1 ` — [` PatternDir `](#input-json-schema-type-patterndir)
- ` anyOf 2 ` — ` null `

### Structure: ` distance1 `

- ` anyOf 1 ` — [` PatternDistanceParam `](#input-json-schema-type-patterndistanceparam)
- ` anyOf 2 ` — ` null `

### Structure: ` distance2 `

- ` anyOf 1 ` — [` PatternDistanceParam `](#input-json-schema-type-patterndistanceparam)
- ` anyOf 2 ` — ` null `

### Structure: ` extent1 `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` extent2 `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` features `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` spacing2 `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` spacing_list1 `

- ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)

### Structure: ` spacing_list2 `

- ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)

### Referenced types

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type NameList

` string ` \| ` array ` of (` string `)

A name, or a list of names (at most 10000).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type NumberExpr

` number ` \| ` string `

A number with no unit, or an expression such as "k / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type PatternDir

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only its direction counts; the spacing sets the step.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type PatternDistanceParam

` string `

A rectangular pattern direction's distance type, as \`features::pattern\_direction\` reads it. enum: ` ["count_spacing", "count_extent", "spacing_extent", "count_list"] `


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
    "NameList": {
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
      "description": "A name, or a list of names (at most 10000)."
    },
    "NumberExpr": {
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
      "description": "A number with no unit, or an expression such as \"k / 2\"."
    },
    "PatternDir": {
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
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only its direction counts; the spacing sets the step."
    },
    "PatternDistanceParam": {
      "description": "A rectangular pattern direction's distance type, as `features::pattern_direction` reads it.",
      "enum": [
        "count_spacing",
        "count_extent",
        "spacing_extent",
        "count_list"
      ],
      "type": "string"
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
  "description": "Copy features, bodies or components in a row, or a grid with a second direction. Give one of\n`features`, `bodies` or `components`. One undo step.",
  "properties": {
    "alignment": {
      "description": "Where the original sits along the first direction. Default: right, the original at the\nstart.",
      "enum": [
        "left",
        "center",
        "right"
      ],
      "type": "string"
    },
    "alignment2": {
      "description": "Where the original sits along the second direction. Default: right.",
      "enum": [
        "left",
        "center",
        "right"
      ],
      "type": "string"
    },
    "bodies": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies to copy, by name. Used when `components` is left out or empty."
    },
    "body_name": {
      "default": null,
      "description": "The new body's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "body_name_start": {
      "description": "First copy index for {i}, default 1.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "body_name_template": {
      "description": "Copy name template: {i} is the copy index, {j} the body within a feature copy.\nMultiple new bodies per feature copy require {j}. Originals keep their names.",
      "type": [
        "string",
        "null"
      ]
    },
    "body_names": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Names for the new bodies, in order."
    },
    "components": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The components to place more of, by id or name. The reply then lists the new occurrences."
    },
    "copy_at_end1": {
      "default": null,
      "description": "`spacing_extent`: one more copy exactly at the extent's end when the spacing doesn't divide\nit, so only the last gap is shorter. Default false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "copy_at_end2": {
      "default": null,
      "description": "As `copy_at_end1`, along the second direction.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "count1": {
      "$ref": "#/$defs/NumberExpr",
      "description": "How many along the first direction, the original included: a whole number or an\nexpression that gives one. Not needed with `spacing_extent`."
    },
    "count2": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How many along the second direction, the original included."
    },
    "dir1": {
      "$ref": "#/$defs/PatternDir",
      "description": "The first direction."
    },
    "dir2": {
      "anyOf": [
        {
          "$ref": "#/$defs/PatternDir"
        },
        {
          "type": "null"
        }
      ],
      "description": "A second direction, for a grid. Default: none, a single row."
    },
    "distance1": {
      "anyOf": [
        {
          "$ref": "#/$defs/PatternDistanceParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "What sets the first direction's copies: `count_spacing` (the default: `count1` and\n`spacing1`), `count_extent` (`count1` and `extent1`; the spacing is the extent divided by\none less than the count) or `spacing_extent` (`spacing1` and `extent1`; as many copies as\nfit, none past the extent's end) or `count_list` (`count1` and `spacing_list1`)."
    },
    "distance2": {
      "anyOf": [
        {
          "$ref": "#/$defs/PatternDistanceParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "What sets the second direction's copies, as `distance1`."
    },
    "extent1": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The distance from the first copy to the last along the first direction, greater than\nzero, for `count_extent` and `spacing_extent`."
    },
    "extent2": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The extent along the second direction."
    },
    "features": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The features to copy, by name. Used when `bodies` and `components` are left out or empty."
    },
    "join": {
      "description": "Join the bodies copied from and their copies where they touch or overlap, so a part\npatterned from one piece is one body at any count; copies that touch nothing stay bodies of\ntheir own (#21625). Default: false, every copy a body of its own.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "participants": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies taking part, each an existing body or `*`; what that changes depends on the\nfeature."
    },
    "reversed": {
      "description": "Flip the first direction; for an even count centred, selects the extra side.",
      "type": "boolean"
    },
    "reversed2": {
      "description": "Flip the second direction.",
      "type": "boolean"
    },
    "spacing1": {
      "$ref": "#/$defs/LengthExpr",
      "description": "The step between neighbours along the first direction. Not needed with `count_extent`."
    },
    "spacing2": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The step between neighbours along the second direction."
    },
    "spacing_list1": {
      "description": "`count_list`: the gaps between neighbours along the first direction, each greater than\nzero, used in turn and from the start again: `[10, 20, 30]` with a count of 5 puts the\ncopies at 10, 30, 60 and 70. Centred, the list runs out from the original on both sides.",
      "items": {
        "$ref": "#/$defs/LengthExpr"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "spacing_list2": {
      "description": "As `spacing_list1`, along the second direction.",
      "items": {
        "$ref": "#/$defs/LengthExpr"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "required": [
    "dir1"
  ],
  "title": "PatternRectangularParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the patterns return: \`solid.pattern.rectangular\`, \`solid.pattern.circular\` and \`solid.pattern.path\` all finish through \`features::finish\_pattern\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

This schema is composed with ` anyOf `. Each object variant is shown separately; the exact JSON Schema below remains authoritative.

### anyOf variant 1

With \`features\` or \`bodies\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` body_name_start ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` body_name_template ` | ` string \| null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### anyOf variant 2

With \`components\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrences ` | ` array ` of (` integer `) | Yes | The new occurrences' ids. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |



### Referenced types

#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NoticeAction

` object `

A command a notice offers to run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes | The command's id. |  |
| ` label ` | ` string ` | Yes | The action's label. |  |
| ` params ` | ` not specified ` | Yes | Its parameters. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FeatureNotice": {
      "description": "Something a feature's result tells the user without stopping them, with an action to take.",
      "properties": {
        "action": {
          "$ref": "#/$defs/NoticeAction",
          "description": "The command that changes the feature as the notice offers."
        },
        "contact": {
          "description": "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "description": "The text to show.",
          "type": "string"
        }
      },
      "required": [
        "message",
        "contact",
        "action"
      ],
      "type": "object"
    },
    "NoticeAction": {
      "description": "A command a notice offers to run.",
      "properties": {
        "command": {
          "description": "The command's id.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "label": {
          "description": "The action's label.",
          "type": "string"
        },
        "params": {
          "description": "Its parameters."
        }
      },
      "required": [
        "label",
        "command",
        "params"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "With `features` or `bodies`.",
      "properties": {
        "bodies": {
          "description": "Every body after the feature.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "body_name_start": {
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "body_name_template": {
          "type": [
            "string",
            "null"
          ]
        },
        "changed_bodies": {
          "description": "Bodies that were there before and now have other geometry.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "created_bodies": {
          "description": "The bodies the feature made.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "feature": {
          "description": "The new feature's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "ms": {
          "description": "How long the feature took to evaluate, in milliseconds.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "name": {
          "description": "The new feature's name.",
          "type": "string"
        },
        "notice": {
          "anyOf": [
            {
              "$ref": "#/$defs/FeatureNotice"
            },
            {
              "type": "null"
            }
          ],
          "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "removed_bodies": {
          "description": "Bodies that are gone.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "warning": {
          "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "feature",
        "name",
        "bodies",
        "created_bodies",
        "changed_bodies",
        "removed_bodies",
        "warning",
        "ms"
      ],
      "type": "object"
    },
    {
      "description": "With `components`.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrences": {
          "description": "The new occurrences' ids.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "occurrences"
      ],
      "type": "object"
    }
  ],
  "description": "What the patterns return: `solid.pattern.rectangular`, `solid.pattern.circular` and\n`solid.pattern.path` all finish through `features::finish_pattern`.",
  "title": "PatternResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
features: [names] | bodies: [names] | components: [names]; body_name_start?: integer >= 0 (default 1); body_name_template?: string template (body or feature copies, join false; {i} starts at body_name_start (default 1); {j} required for multiple new bodies per feature copy; original unchanged); dir1: [x,y,z]; count1; spacing1; dir2?, count2?, spacing2?; distance1?, distance2?: count_spacing|count_extent|spacing_extent|count_list (what sets each direction; default count_spacing; count_extent: count<k> and extent<k>, the distance from the first copy to the last, spacing = extent / (count - 1); spacing_extent: spacing<k> and extent<k>, as many copies as fit, none past the extent's end; count_list: count<k> and spacing_list<k>); extent1?, extent2?: expr (greater than zero); copy_at_end1?, copy_at_end2?: bool (spacing_extent: one more copy exactly at the extent's end when the spacing doesn't divide it, so only the last gap is shorter); spacing_list1?, spacing_list2?: [expr] (count_list: the gaps between neighbours, each greater than zero, used in turn and from the start again: [10, 20, 30] with count 5 puts copies at 10, 30, 60 and 70; centred, out from the original on both sides); alignment?, alignment2?: left|center|right (default right; counts include the original); reversed?, reversed2?: bool (Flip); join?: bool (join the bodies copied from and their copies where they touch or overlap; copies that touch nothing stay bodies of their own; default false)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "pattern_rect",
  "id": "solid.pattern.rectangular",
  "label": "Rectangular Pattern",
  "panel": "CREATE",
  "params": "features: [names] | bodies: [names] | components: [names]; body_name_start?: integer >= 0 (default 1); body_name_template?: string template (body or feature copies, join false; {i} starts at body_name_start (default 1); {j} required for multiple new bodies per feature copy; original unchanged); dir1: [x,y,z]; count1; spacing1; dir2?, count2?, spacing2?; distance1?, distance2?: count_spacing|count_extent|spacing_extent|count_list (what sets each direction; default count_spacing; count_extent: count<k> and extent<k>, the distance from the first copy to the last, spacing = extent / (count - 1); spacing_extent: spacing<k> and extent<k>, as many copies as fit, none past the extent's end; count_list: count<k> and spacing_list<k>); extent1?, extent2?: expr (greater than zero); copy_at_end1?, copy_at_end2?: bool (spacing_extent: one more copy exactly at the extent's end when the spacing doesn't divide it, so only the last gap is shorter); spacing_list1?, spacing_list2?: [expr] (count_list: the gaps between neighbours, each greater than zero, used in turn and from the start again: [10, 20, 30] with count 5 puts copies at 10, 30, 60 and 70; centred, out from the original on both sides); alignment?, alignment2?: left|center|right (default right; counts include the original); reversed?, reversed2?: bool (Flip); join?: bool (join the bodies copied from and their copies where they touch or overlap; copies that touch nothing stay bodies of their own; default false)",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/solid.pattern.rectangular.md) | unchanged | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/solid.pattern.rectangular.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/solid.pattern.rectangular.md) | metadata changed | input: modified, output: modified |
| 0.54.1 (current) | metadata changed | input: modified, output: modified |
| [0.53.0](../../0.53.0/commands/solid.pattern.rectangular.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/solid.pattern.rectangular.md) | metadata changed | input: modified |
| [0.50.0](../../0.50.0/commands/solid.pattern.rectangular.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/solid.pattern.rectangular.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.pattern.rectangular.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/solid.pattern.rectangular.md) | unchanged | input: introduced, output: introduced |
| [0.43.0](../../0.43.0/commands/solid.pattern.rectangular.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/solid.pattern.rectangular.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
