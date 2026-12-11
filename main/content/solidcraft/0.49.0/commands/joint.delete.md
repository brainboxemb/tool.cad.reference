{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.49.0",
  "title": "joint.delete",
  "type": "reference",
  "url": "/solidcraft/0.49.0/commands/joint.delete.html"
}

[Registry JSON](../../../../solidcraft/0.49.0/commands/joint.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.49.0/describe/joint.delete.json)

## Input JSON Schema

Delete a joint (and the motion links it is in), a joint origin or a motion link. Give \`origin\` to delete a joint origin, or else \`link\` to delete a motion link, or else \`joint\`. With \`origin\` or \`link\` the other keys are not read. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | [` JointKey `](#input-json-schema-type-jointkey) | No | The joint to delete, by id or name. Read only without \`origin\` and \`link\`. |  |
| ` link ` | ` number \| null ` | No | The motion link to delete, by its index in \`joint.list\`'s \`links\` (a negative number is 0). Wins over \`joint\`; not read when \`origin\` is given. | default: ` null `; format: ` "double" ` |
| ` origin ` | ` string \| null ` | No | The joint origin to delete, by name. Wins over \`link\` and \`joint\`. | default: ` null ` |
| ` quiet ` | ` boolean \| null ` | No | Leave out \`dof\` and \`fixed\` in the reply. Read only when a joint is deleted. Default: false. | default: ` null ` |


### Referenced types

#### Input JSON Schema type JointKey

` number \| string `

A joint's id (a number) or its name.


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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "origin"
      ]
    },
    {
      "required": [
        "link"
      ]
    },
    {
      "required": [
        "joint"
      ]
    }
  ],
  "description": "Delete a joint (and the motion links it is in), a joint origin or a motion link. Give\n`origin` to delete a joint origin, or else `link` to delete a motion link, or else `joint`.\nWith `origin` or `link` the other keys are not read. One undo step.",
  "properties": {
    "joint": {
      "$ref": "#/$defs/JointKey",
      "description": "The joint to delete, by id or name. Read only without `origin` and `link`."
    },
    "link": {
      "default": null,
      "description": "The motion link to delete, by its index in `joint.list`'s `links` (a negative number is\n0). Wins over `joint`; not read when `origin` is given.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "origin": {
      "default": null,
      "description": "The joint origin to delete, by name. Wins over `link` and `joint`.",
      "type": [
        "string",
        "null"
      ]
    },
    "quiet": {
      "default": null,
      "description": "Leave out `dof` and `fixed` in the reply. Read only when a joint is deleted. Default:\nfalse.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "DeleteJointParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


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
  "anyOf": [
    {
      "description": "A joint origin (`origin`).",
      "properties": {
        "deleted_origin": {
          "description": "The origin's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joints": {
          "description": "How many joints there are (the joints are not deleted with it).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "deleted_origin",
        "joints"
      ],
      "type": "object"
    },
    {
      "description": "A motion link (`link`).",
      "properties": {
        "deleted_link": {
          "description": "The link's index.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "deleted_link"
      ],
      "type": "object"
    },
    {
      "description": "A joint, with the motion links it was in; the rest is re-solved.",
      "properties": {
        "conflicts": {
          "description": "The joints that disagree with the placement found through others.",
          "items": {
            "$ref": "#/$defs/JointProblem"
          },
          "type": "array"
        },
        "deleted": {
          "description": "The joint's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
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
        }
      },
      "required": [
        "conflicts",
        "errors",
        "deleted"
      ],
      "type": "object"
    }
  ],
  "description": "What `joint.delete` returns.",
  "properties": {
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
    }
  },
  "title": "DeleteJointResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
joint: id|name (or origin: name, link: index)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "joint.delete",
  "label": "Delete Joint",
  "panel": "",
  "params": "joint: id|name (or origin: name, link: index)",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/joint.delete.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/joint.delete.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/joint.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/joint.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/joint.delete.md) | unchanged | output: modified |
| [0.52.0](../../0.52.0/commands/joint.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/joint.delete.md) | unchanged | unchanged |
| 0.49.0 (current) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/joint.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/joint.delete.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/joint.delete.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/joint.delete.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
