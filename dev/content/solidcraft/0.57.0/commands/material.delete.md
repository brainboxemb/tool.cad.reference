{
  "referenceBackend": "solidcraft",
  "referenceCategory": "material",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "material.delete",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/material.delete.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/material.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/material.delete.json)

## Input JSON Schema

Delete a physical material this design defines. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` material ` | [` MaterialRef `](#input-json-schema-type-materialref) | Yes | The material, one this design defines. |  |
| ` replace ` | ` string \| null ` | No | Another material, built-in or this design's, for the bodies and configuration cells that use the deleted one. Without it, a material in use is refused. | default: ` null ` |


### Referenced types

#### Input JSON Schema type MaterialRef

` string `

A material, by name (letter case doesn't matter).


### Exact Input JSON Schema

```json
{
  "$defs": {
    "MaterialRef": {
      "description": "A material, by name (letter case doesn't matter).",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete a physical material this design defines. One undo step.",
  "properties": {
    "material": {
      "$ref": "#/$defs/MaterialRef",
      "description": "The material, one this design defines."
    },
    "replace": {
      "default": null,
      "description": "Another material, built-in or this design's, for the bodies and configuration cells that\nuse the deleted one. Without it, a material in use is refused.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "material"
  ],
  "title": "MaterialDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`material.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | The bodies that used it. |  |
| ` deleted ` | ` string ` | Yes | The deleted material's name. |  |
| ` replaced_by ` | ` string \| null ` | Yes | The material its bodies and configuration cells now use; \`null\` when it wasn't in use. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `material.delete` returns.",
  "properties": {
    "bodies": {
      "description": "The bodies that used it.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "deleted": {
      "description": "The deleted material's name.",
      "type": "string"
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
    "replaced_by": {
      "description": "The material its bodies and configuration cells now use; `null` when it wasn't in use.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "deleted",
    "replaced_by",
    "bodies"
  ],
  "title": "MaterialDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
material: a material defined in this design; replace?: material for the bodies and configuration cells that use it (without it, a material in use is refused)
```

```json
{
  "disabled_reason": "the design defines no physical materials (material.create)",
  "enabled": false,
  "icon": "delete",
  "id": "material.delete",
  "label": "Delete Physical Material",
  "panel": "",
  "params": "material: a material defined in this design; replace?: material for the bodies and configuration cells that use it (without it, a material in use is refused)",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/material.delete.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/material.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/material.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/material.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/material.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/material.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/material.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/material.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/material.delete.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/material.delete.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/material.delete.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
