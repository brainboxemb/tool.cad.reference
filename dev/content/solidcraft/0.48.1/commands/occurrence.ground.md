{
  "referenceBackend": "solidcraft",
  "referenceCategory": "occurrence",
  "referenceKind": "command",
  "referenceVersion": "0.48.1",
  "title": "occurrence.ground",
  "type": "reference",
  "url": "/solidcraft/0.48.1/commands/occurrence.ground.html"
}

[Registry JSON](../../../../solidcraft/0.48.1/commands/occurrence.ground.json) · [Exact engine.describe JSON](../../../../solidcraft/0.48.1/describe/occurrence.ground.json)

## Input JSON Schema

Ground a placement, or let it go (a grounded part stays where it is when joints move things). Without \`grounded\` it toggles.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | [` OccurrenceRef `](#input-json-schema-type-occurrenceref) | Yes | The occurrence, by id or name. |  |
| ` grounded ` | ` boolean \| null ` | No | \`true\` grounds it, \`false\` frees it. Default: toggle. | default: ` null ` |
| ` path ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) | No | The occurrence's exact placement, as occurrence ids from the top of the design (1 to 64), ending in \`occurrence\`. It is only checked. |  |


### Referenced types

#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type OccurrenceRef

` number \| string `

An occurrence's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "OccurrencePath": {
      "description": "An exact placement path: 1 to 64 occurrence ids from the root down.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    },
    "OccurrenceRef": {
      "description": "An occurrence's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Ground a placement, or let it go (a grounded part stays where it is when joints move\nthings). Without `grounded` it toggles.",
  "properties": {
    "grounded": {
      "default": null,
      "description": "`true` grounds it, `false` frees it. Default: toggle.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "occurrence": {
      "$ref": "#/$defs/OccurrenceRef",
      "description": "The occurrence, by id or name."
    },
    "path": {
      "$ref": "#/$defs/OccurrencePath",
      "description": "The occurrence's exact placement, as occurrence ids from the top of the design (1 to 64),\nending in `occurrence`. It is only checked."
    }
  },
  "required": [
    "occurrence"
  ],
  "title": "GroundParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`occurrence.ground\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conflicts ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that disagree with the placement found through others. |  |
| ` errors ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that could not be applied (a lost origin, an expression that no longer works). |  |
| ` grounded ` | ` boolean ` | Yes | Whether it is grounded now. |  |
| ` moved ` | ` array ` of (` string `) | Yes | Names of occurrences whose world placement changed in the solve (their first path when nested in a component placed more than once). Empty also when already correctly placed. |  |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` transform ` | ` array ` of (` array ` of (` number `)) | Yes | The resulting placement within its parent, in the design's column-major matrix form. | minItems: ` 4 `; maxItems: ` 4 ` |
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

### Structure: ` moved `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` transform `

- ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
    - ` Array item ` — ` number `: format: ` "double" `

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
  "description": "What `occurrence.ground` returns.",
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
    "grounded": {
      "description": "Whether it is grounded now.",
      "type": "boolean"
    },
    "moved": {
      "description": "Names of occurrences whose world placement changed in the solve (their first path when\nnested in a component placed more than once). Empty also when already correctly placed.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "occurrence": {
      "description": "The occurrence, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "transform": {
      "description": "The resulting placement within its parent, in the design's column-major matrix form.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": "array"
      },
      "maxItems": 4,
      "minItems": 4,
      "type": "array"
    }
  },
  "required": [
    "occurrence",
    "grounded",
    "transform",
    "moved",
    "conflicts",
    "errors"
  ],
  "title": "GroundResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrence; grounded?: bool (default toggles) → grounded; transform: placement within its parent; moved: names of occurrences whose world placement changed; errors, conflicts: joint issues in the assembly solve
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "ground",
  "id": "occurrence.ground",
  "label": "Ground",
  "panel": "",
  "params": "occurrence; grounded?: bool (default toggles) → grounded; transform: placement within its parent; moved: names of occurrences whose world placement changed; errors, conflicts: joint issues in the assembly solve",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/occurrence.ground.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/occurrence.ground.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/occurrence.ground.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/occurrence.ground.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/occurrence.ground.md) | unchanged | output: modified |
| [0.52.0](../../0.52.0/commands/occurrence.ground.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/occurrence.ground.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/occurrence.ground.md) | unchanged | unchanged |
| 0.48.1 (current) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/occurrence.ground.md) | metadata changed | output: modified |
| [0.43.0](../../0.43.0/commands/occurrence.ground.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/occurrence.ground.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
