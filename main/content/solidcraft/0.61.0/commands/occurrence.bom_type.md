{
  "referenceBackend": "solidcraft",
  "referenceCategory": "occurrence",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "occurrence.bom_type",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/occurrence.bom_type.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/occurrence.bom_type.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/occurrence.bom_type.json)

## Input JSON Schema

Let one occurrence count as another bill of materials type in every bill of materials, in place of its component's, or as its component again. An occurrence inside a subassembly belongs to its definition, so the type holds wherever the subassembly is placed. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bom_type ` | ` string ` \| ` null ` | Yes | The type it counts as, or \`same\_as\_component\` (or null) for its component's. |  |
| ` occurrence ` | [` IdOrName `](#input-json-schema-type-idorname) | Yes | The occurrence: its id, or its name. |  |
| ` path ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) | No | Its placement, checked when given: the occurrence ids from the design down to it. |  |


### Structure: ` bom_type `

- ` anyOf 1 ` — ` string `: enum: ` ["normal", "phantom", "reference", "purchased", "inseparable", "same_as_component"] `
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

Occurrence ids from the design down to the placement. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "OccurrencePath": {
      "description": "Occurrence ids from the design down to the placement.",
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Let one occurrence count as another bill of materials type in every bill of materials, in\nplace of its component's, or as its component again. An occurrence inside a subassembly\nbelongs to its definition, so the type holds wherever the subassembly is placed. One undo step.",
  "properties": {
    "bom_type": {
      "anyOf": [
        {
          "enum": [
            "normal",
            "phantom",
            "reference",
            "purchased",
            "inseparable",
            "same_as_component"
          ],
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "description": "The type it counts as, or `same_as_component` (or null) for its component's."
    },
    "occurrence": {
      "$ref": "#/$defs/IdOrName",
      "description": "The occurrence: its id, or its name."
    },
    "path": {
      "$ref": "#/$defs/OccurrencePath",
      "description": "Its placement, checked when given: the occurrence ids from the design down to it."
    }
  },
  "required": [
    "occurrence",
    "bom_type"
  ],
  "title": "OccurrenceBomTypeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`occurrence.bom\_type\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bom_type ` | ` string ` | Yes | Its own type now, or \`same\_as\_component\`. |  |
| ` changed ` | ` boolean ` | Yes | Whether this call changed it (an undo step). |  |
| ` effective ` | ` string ` | Yes | The type it counts as: its own, else its component's. |  |
| ` occurrence ` | ` integer ` | Yes | The occurrence's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `occurrence.bom_type` returns.",
  "properties": {
    "bom_type": {
      "description": "Its own type now, or `same_as_component`.",
      "type": "string"
    },
    "changed": {
      "description": "Whether this call changed it (an undo step).",
      "type": "boolean"
    },
    "effective": {
      "description": "The type it counts as: its own, else its component's.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "occurrence": {
      "description": "The occurrence's id.",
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
    }
  },
  "required": [
    "occurrence",
    "bom_type",
    "effective",
    "changed"
  ],
  "title": "OccurrenceBomTypeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrence: id or name; path?: [occurrence ids] (checked when given); bom_type: normal|phantom|reference|purchased|inseparable (this occurrence counts as that type in every bill of materials, in place of its component's; an occurrence inside a subassembly belongs to its definition, so the type holds wherever the subassembly is placed) | same_as_component or null (as its component again). One undo step → occurrence, bom_type (its own, or same_as_component), effective (the type it counts as), changed
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bom",
  "id": "occurrence.bom_type",
  "label": "Bill of Materials Type",
  "panel": "",
  "params": "occurrence: id or name; path?: [occurrence ids] (checked when given); bom_type: normal|phantom|reference|purchased|inseparable (this occurrence counts as that type in every bill of materials, in place of its component's; an occurrence inside a subassembly belongs to its definition, so the type holds wherever the subassembly is placed) | same_as_component or null (as its component again). One undo step → occurrence, bom_type (its own, or same_as_component), effective (the type it counts as), changed",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/occurrence.bom_type.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/occurrence.bom_type.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/occurrence.bom_type.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/occurrence.bom_type.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/occurrence.bom_type.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/occurrence.bom_type.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/occurrence.bom_type.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/occurrence.bom_type.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/occurrence.bom_type.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
