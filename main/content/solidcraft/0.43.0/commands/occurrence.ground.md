{
  "referenceBackend": "solidcraft",
  "referenceCategory": "occurrence",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "occurrence.ground",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/occurrence.ground.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/occurrence.ground.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/occurrence.ground.json)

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
| ` grounded ` | ` boolean ` | Yes | Whether it is grounded now. |  |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `occurrence.ground` returns.",
  "properties": {
    "grounded": {
      "description": "Whether it is grounded now.",
      "type": "boolean"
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
    }
  },
  "required": [
    "occurrence",
    "grounded"
  ],
  "title": "GroundResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrence; grounded?: bool (default toggles)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "ground",
  "id": "occurrence.ground",
  "label": "Ground",
  "panel": "",
  "params": "occurrence; grounded?: bool (default toggles)",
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
| [0.48.1](../../0.48.1/commands/occurrence.ground.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/occurrence.ground.md) | metadata changed | output: modified |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/occurrence.ground.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
