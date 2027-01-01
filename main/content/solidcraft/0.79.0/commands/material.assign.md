{
  "referenceBackend": "solidcraft",
  "referenceCategory": "material",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "material.assign",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/material.assign.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/material.assign.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/material.assign.json)

## Input JSON Schema

Give bodies a physical material (a built-in one, or one made with \`material.create\`), which their mass and density come from. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` string ` \| ` array ` of (` string `) | Yes | The bodies, by name: one or a list, at least one, each an existing body. |  |
| ` entry ` | ` string \| null ` | No | A library material entry's id (\`library.entry.list\`), in place of \`material\`: it is copied into the design with a receipt (\`library.entry.status\`) and assigned in the same undo step. One of SolidCraft's old built-in materials (Steel, ...) is named, not copied. |  |
| ` material ` | ` string ` | No | The material's name (Steel, Aluminum, ABS Plastic, …, or one made with \`material.create\`; \`material.list\` lists them). Letter case and spaces at either end don't matter. |  |


### Structure: ` bodies `

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "material"
      ]
    },
    {
      "required": [
        "entry"
      ]
    }
  ],
  "description": "Give bodies a physical material (a built-in one, or one made with `material.create`), which\ntheir mass and density come from. One undo step.",
  "not": {
    "required": [
      "material",
      "entry"
    ]
  },
  "properties": {
    "bodies": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "minItems": 1,
          "type": "array"
        }
      ],
      "description": "The bodies, by name: one or a list, at least one, each an existing body."
    },
    "entry": {
      "description": "A library material entry's id (`library.entry.list`), in place of `material`: it is copied\ninto the design with a receipt (`library.entry.status`) and assigned in the same undo step.\nOne of SolidCraft's old built-in materials (Steel, ...) is named, not copied.",
      "type": [
        "string",
        "null"
      ]
    },
    "material": {
      "description": "The material's name (Steel, Aluminum, ABS Plastic, …, or one made with `material.create`;\n`material.list` lists them). Letter case and spaces at either end don't matter.",
      "type": "string"
    }
  },
  "required": [
    "bodies"
  ],
  "title": "MaterialAssignParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`material.assign\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies that got the material. |  |
| ` material ` | ` string ` | Yes | The material's name as the design has it. |  |
| ` entry ` | ` string \| null ` | No | The library entry given, when \`entry\` named the material. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` reused ` | ` boolean \| null ` | No | Whether an earlier copy of the entry was used; absent when nothing was copied (an old built-in material is named, not copied). |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `material.assign` returns.",
  "properties": {
    "bodies": {
      "description": "The bodies that got the material.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "entry": {
      "description": "The library entry given, when `entry` named the material.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "material": {
      "description": "The material's name as the design has it.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "reused": {
      "description": "Whether an earlier copy of the entry was used; absent when nothing was copied (an old\nbuilt-in material is named, not copied).",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "bodies",
    "material"
  ],
  "title": "MaterialAssignResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
bodies: [names]; material: name (Steel, Aluminum, ABS Plastic, …, or one made with material.create; `material.list`) | entry: a library entry's id (library.entry.list), copied into the design with its receipt in the same undo step (an old built-in material is named, not copied) → entry?, reused?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "material",
  "id": "material.assign",
  "label": "Physical Material",
  "panel": "MODIFY",
  "params": "bodies: [names]; material: name (Steel, Aluminum, ABS Plastic, …, or one made with material.create; `material.list`) | entry: a library entry's id (library.entry.list), copied into the design with its receipt in the same undo step (an old built-in material is named, not copied) → entry?, reused?",
  "ribbon": [
    {
      "group": "Materials",
      "in_menu": false,
      "label": "Material",
      "tab": "Manage"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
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
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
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
