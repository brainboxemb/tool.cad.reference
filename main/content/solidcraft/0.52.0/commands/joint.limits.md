{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.52.0",
  "title": "joint.limits",
  "type": "reference",
  "url": "/solidcraft/0.52.0/commands/joint.limits.html"
}

[Registry JSON](../../../../solidcraft/0.52.0/commands/joint.limits.json) · [Exact engine.describe JSON](../../../../solidcraft/0.52.0/describe/joint.limits.json)

## Input JSON Schema

Set one of a joint's value limits, or clear it. A value already past the new limit moves to it. Give \`min\` and \`max\` together, or neither to clear.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | [` JointKey `](#input-json-schema-type-jointkey) | Yes | The joint, by id or name. |  |
| ` index ` | ` number \| null ` | No | Which value, counted from zero (0 for a revolute joint's angle); a negative number is 0. Default: 0. | default: ` null `; format: ` "double" ` |
| ` max ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | The highest the value goes, as \`min\`. |  |
| ` min ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | The lowest the value goes, in degrees or mm, or an expression. With \`max\`; leave both out to clear the limit. |  |
| ` quiet ` | ` boolean \| null ` | No | Leave out \`dof\` and \`fixed\` in the reply. Default: false. | default: ` null ` |


### Referenced types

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
  "dependentRequired": {
    "max": [
      "min"
    ],
    "min": [
      "max"
    ]
  },
  "description": "Set one of a joint's value limits, or clear it. A value already past the new limit moves to\nit. Give `min` and `max` together, or neither to clear.",
  "properties": {
    "index": {
      "default": null,
      "description": "Which value, counted from zero (0 for a revolute joint's angle); a negative number is 0.\nDefault: 0.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "joint": {
      "$ref": "#/$defs/JointKey",
      "description": "The joint, by id or name."
    },
    "max": {
      "$ref": "#/$defs/JointValue",
      "description": "The highest the value goes, as `min`."
    },
    "min": {
      "$ref": "#/$defs/JointValue",
      "description": "The lowest the value goes, in degrees or mm, or an expression. With `max`; leave both out\nto clear the limit."
    },
    "quiet": {
      "default": null,
      "description": "Leave out `dof` and `fixed` in the reply. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "joint"
  ],
  "title": "JointLimitsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.limits\` and \`joint.solve\` return: the solve.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conflicts ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that disagree with the placement found through others. |  |
| ` errors ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that could not be applied (a lost origin, an expression that no longer works). |  |
| ` dof ` | ` array \| null ` | No | Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with \`quiet\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fixed ` | ` array \| null ` | No | The occurrences fixed in place (grounded, or the root), by id. Left out with \`quiet\`. |  |
| ` omitted ` | [` Omitted `](#output-json-schema-type-omitted) \| ` null ` | No | With \`dof\_free\_only\`: how many occurrences were left out of \`dof\`. Left out when none were. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` conflicts `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` dof `

- ` Array item ` — [` OccurrenceDof `](#output-json-schema-type-occurrencedof)

### Structure: ` errors `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` fixed `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` omitted `

- ` anyOf 1 ` — [` Omitted `](#output-json-schema-type-omitted)
- ` anyOf 2 ` — ` null `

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


#### Output JSON Schema type Omitted

` object `

The rows a filter left out of a reply, counted so that a caller knows they are there.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` by_type ` | ` object ` | No | Those joints by type (as \`type\` names them). |  |
| ` dof ` | ` integer ` | No | How many occurrences were left out of \`dof\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` floating ` | ` integer ` | No | How many floating chains were left out. | minimum: ` 0 `; format: ` "uint" ` |
| ` joints ` | ` integer ` | No | How many joints were left out. | minimum: ` 0 `; format: ` "uint" ` |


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
    },
    "Omitted": {
      "description": "The rows a filter left out of a reply, counted so that a caller knows they are there.",
      "properties": {
        "by_type": {
          "additionalProperties": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "description": "Those joints by type (as `type` names them).",
          "type": "object"
        },
        "dof": {
          "description": "How many occurrences were left out of `dof`.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "floating": {
          "description": "How many floating chains were left out.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "joints": {
          "description": "How many joints were left out.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `joint.limits` and `joint.solve` return: the solve.",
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
    "omitted": {
      "anyOf": [
        {
          "$ref": "#/$defs/Omitted"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `dof_free_only`: how many occurrences were left out of `dof`. Left out when none were."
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
    "errors"
  ],
  "title": "SolveResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
joint; index?: value index (default 0); min?, max? (numbers, or expressions the limit then follows as the parameters change; omit both to clear)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "joint",
  "id": "joint.limits",
  "label": "Joint Limits",
  "panel": "",
  "params": "joint; index?: value index (default 0); min?, max? (numbers, or expressions the limit then follows as the parameters change; omit both to clear)",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/joint.limits.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/joint.limits.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/joint.limits.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/joint.limits.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/joint.limits.md) | unchanged | output: modified |
| 0.52.0 (current) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/joint.limits.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/joint.limits.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/joint.limits.md) | metadata changed | output: modified |
| [0.45.0](../../0.45.0/commands/joint.limits.md) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/joint.limits.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/joint.limits.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
