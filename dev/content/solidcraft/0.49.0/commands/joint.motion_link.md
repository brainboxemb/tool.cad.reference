{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.49.0",
  "title": "joint.motion_link",
  "type": "reference",
  "url": "/solidcraft/0.49.0/commands/joint.motion_link.html"
}

[Registry JSON](../../../../solidcraft/0.49.0/commands/joint.motion_link.json) · [Exact engine.describe JSON](../../../../solidcraft/0.49.0/describe/joint.motion_link.json)

## Input JSON Schema

Tie one joint's value to another's: b = ratio · a + offset, in b's units, so that when a is driven b follows. The link starts at b's value now (the offset is \`offset\`, or 0). A joint follows one link at most, and two joints may not drive each other.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` JointKey `](#input-json-schema-type-jointkey) | Yes | The driving joint, by id or name. |  |
| ` b ` | [` JointKey `](#input-json-schema-type-jointkey) | Yes | The driven joint, by id or name. Not the same joint as \`a\`. |  |
| ` ratio ` | [` FiniteNumber `](#input-json-schema-type-finitenumber) | Yes | b's units per a's, per degree for an angle (mm per degree for an angle driving a distance, degrees per mm the other way round). |  |
| ` ia ` | ` number \| null ` | No | Which of a's values drives, counted from zero (a negative number is 0). Default: 0. | default: ` null `; format: ` "double" ` |
| ` ib ` | ` number \| null ` | No | Which of b's values follows, counted from zero (a negative number is 0). Default: 0. | default: ` null `; format: ` "double" ` |
| ` link ` | ` integer ` | No | Replace that motion link (its index in \`joint.list\`'s \`links\`) instead of adding one. | minimum: ` 0 `; format: ` "uint64" ` |
| ` offset ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | The offset in b's units (degrees for an angle, mm for a distance), or an expression. Default: 0. |  |
| ` quiet ` | ` boolean \| null ` | No | Leave out \`dof\` and \`fixed\` in the reply. Default: false. | default: ` null ` |


### Referenced types

#### Input JSON Schema type FiniteNumber

` number `

A number below 1e9 in size. exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `


#### Input JSON Schema type JointKey

` number \| string `

A joint's id (a number) or its name.


#### Input JSON Schema type JointValue

` number ` \| ` string `

A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as "width / 2" or "30 deg".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "FiniteNumber": {
      "description": "A number below 1e9 in size.",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    },
    "JointKey": {
      "description": "A joint's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "JointValue": {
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
      "description": "A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as \"width / 2\" or \"30 deg\"."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Tie one joint's value to another's: b = ratio · a + offset, in b's units, so that when a is\ndriven b follows. The link starts at b's value now (the offset is `offset`, or 0). A joint\nfollows one link at most, and two joints may not drive each other.",
  "properties": {
    "a": {
      "$ref": "#/$defs/JointKey",
      "description": "The driving joint, by id or name."
    },
    "b": {
      "$ref": "#/$defs/JointKey",
      "description": "The driven joint, by id or name. Not the same joint as `a`."
    },
    "ia": {
      "default": null,
      "description": "Which of a's values drives, counted from zero (a negative number is 0). Default: 0.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "ib": {
      "default": null,
      "description": "Which of b's values follows, counted from zero (a negative number is 0). Default: 0.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "link": {
      "description": "Replace that motion link (its index in `joint.list`'s `links`) instead of adding one.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "offset": {
      "$ref": "#/$defs/JointValue",
      "description": "The offset in b's units (degrees for an angle, mm for a distance), or an expression.\nDefault: 0."
    },
    "quiet": {
      "default": null,
      "description": "Leave out `dof` and `fixed` in the reply. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "ratio": {
      "$ref": "#/$defs/FiniteNumber",
      "description": "b's units per a's, per degree for an angle (mm per degree for an angle driving a distance,\ndegrees per mm the other way round)."
    }
  },
  "required": [
    "a",
    "b",
    "ratio"
  ],
  "title": "MotionLinkParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.motion\_link\` returns: the solve, then the motion link made or replaced.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conflicts ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that disagree with the placement found through others. |  |
| ` errors ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that could not be applied (a lost origin, an expression that no longer works). |  |
| ` link ` | ` integer ` | Yes | The motion link made (or replaced), by its index in \`joint.list\`'s \`links\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` dof ` | ` array \| null ` | No | Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with \`quiet\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fixed ` | ` array \| null ` | No | The occurrences fixed in place (grounded, or the root), by id. Left out with \`quiet\`. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` conflicts `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` dof `

- ` Array item ` — [` OccurrenceDof `](#output-json-schema-type-occurrencedof)

### Structure: ` errors `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` fixed `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type JointProblem

` object `

A joint the solve reports: its id, name and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The joint's name. |  |
| ` why ` | ` string ` | Yes | Why it conflicts or could not be applied. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OccurrenceDof

` object `

The degrees of freedom one occurrence keeps (6 free, 0 fixed).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | Its remaining degrees of freedom. | minimum: ` 0 `; format: ` "uint" ` |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "JointProblem": {
      "description": "A joint the solve reports: its id, name and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "The joint's name.",
          "type": "string"
        },
        "why": {
          "description": "Why it conflicts or could not be applied.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "why"
      ],
      "type": "object"
    },
    "OccurrenceDof": {
      "description": "The degrees of freedom one occurrence keeps (6 free, 0 fixed).",
      "properties": {
        "dof": {
          "description": "Its remaining degrees of freedom.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrence, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "occurrence",
        "dof"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `joint.motion_link` returns: the solve, then the motion link made or replaced.",
  "properties": {
    "conflicts": {
      "description": "The joints that disagree with the placement found through others.",
      "items": {
        "$ref": "#/$defs/JointProblem"
      },
      "type": "array"
    },
    "dof": {
      "description": "Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with `quiet`.",
      "items": {
        "$ref": "#/$defs/OccurrenceDof"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "errors": {
      "description": "The joints that could not be applied (a lost origin, an expression that no longer works).",
      "items": {
        "$ref": "#/$defs/JointProblem"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fixed": {
      "description": "The occurrences fixed in place (grounded, or the root), by id. Left out with `quiet`.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "link": {
      "description": "The motion link made (or replaced), by its index in `joint.list`'s `links`.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    "conflicts",
    "errors",
    "link"
  ],
  "title": "MotionLinkResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
a, b: joints; ratio (b = ratio · a + offset): b's units per a's (mm per deg for an angle driving a distance); offset?: in b's units (deg for an angle, mm for a distance, or an expression); ia?, ib?: value indices (default 0); link?: index (put this link in place of that motion link, as the gear and cam commands do) → link: the link's index, as joint.list numbers them
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "motion_link",
  "id": "joint.motion_link",
  "label": "Motion Link",
  "panel": "ASSEMBLE",
  "params": "a, b: joints; ratio (b = ratio · a + offset): b's units per a's (mm per deg for an angle driving a distance); offset?: in b's units (deg for an angle, mm for a distance, or an expression); ia?, ib?: value indices (default 0); link?: index (put this link in place of that motion link, as the gear and cam commands do) → link: the link's index, as joint.list numbers them",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/joint.motion_link.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/joint.motion_link.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/joint.motion_link.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/joint.motion_link.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/joint.motion_link.md) | unchanged | output: modified |
| [0.52.0](../../0.52.0/commands/joint.motion_link.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/joint.motion_link.md) | unchanged | unchanged |
| 0.49.0 (current) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/joint.motion_link.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/joint.motion_link.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/joint.motion_link.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/joint.motion_link.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
