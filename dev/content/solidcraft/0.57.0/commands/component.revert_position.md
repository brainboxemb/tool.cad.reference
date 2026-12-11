{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "component.revert_position",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/component.revert_position.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/component.revert_position.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/component.revert_position.json)

## Input JSON Schema

Drop pending occurrence moves, putting the occurrences back where they were captured. Without \`occurrences\`, the joints also go back to the values Capture Position saved, clamped to their limits. One undo step, not a history step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrences ` | [` OccurrenceIds `](#input-json-schema-type-occurrenceids) | No | The occurrences to put back, by id. Default: every one with a pending move. |  |


### Referenced types

#### Input JSON Schema type OccurrenceIds

` array ` of (` integer `)

1 to 10000 occurrence ids. minItems: ` 1 `; maxItems: ` 10000 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "OccurrenceIds": {
      "description": "1 to 10000 occurrence ids.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Drop pending occurrence moves, putting the occurrences back where they were captured. Without\n`occurrences`, the joints also go back to the values Capture Position saved, clamped to their\nlimits. One undo step, not a history step.",
  "properties": {
    "occurrences": {
      "$ref": "#/$defs/OccurrenceIds",
      "description": "The occurrences to put back, by id. Default: every one with a pending move."
    }
  },
  "title": "RevertPositionParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.revert\_position\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joints ` | ` integer ` | Yes | How many joints went back to the values Capture Position saved (clamped to their limits). Only when every occurrence is reverted (no \`occurrences\`). | minimum: ` 0 `; format: ` "uint" ` |
| ` reverted ` | ` integer ` | Yes | How many pending moves were dropped. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.revert_position` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joints": {
      "description": "How many joints went back to the values Capture Position saved (clamped to their\nlimits). Only when every occurrence is reverted (no `occurrences`).",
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
    },
    "reverted": {
      "description": "How many pending moves were dropped.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "reverted",
    "joints"
  ],
  "title": "RevertPositionResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrences?: [ids] (default all); drops selected pending occurrence moves; with no occurrences the joints also go back to the values Capture Position saved (clamped to limits) → reverted, joints
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "revert",
  "id": "component.revert_position",
  "label": "Revert Position",
  "panel": "POSITION",
  "params": "occurrences?: [ids] (default all); drops selected pending occurrence moves; with no occurrences the joints also go back to the values Capture Position saved (clamped to limits) → reverted, joints",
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
| [0.61.0](../../0.61.0/commands/component.revert_position.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.revert_position.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.revert_position.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.revert_position.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.revert_position.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.revert_position.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.revert_position.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.revert_position.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.revert_position.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.revert_position.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.revert_position.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
