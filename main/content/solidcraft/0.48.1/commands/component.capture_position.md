{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.48.1",
  "title": "component.capture_position",
  "type": "reference",
  "url": "/solidcraft/0.48.1/commands/component.capture_position.html"
}

[Registry JSON](../../../../solidcraft/0.48.1/commands/component.capture_position.json) · [Exact engine.describe JSON](../../../../solidcraft/0.48.1/describe/component.capture_position.json)

## Input JSON Schema

Make every pending occurrence move the occurrence's placement, and save every moving joint's current values for Revert Position. The exploded view is shown, never captured: it stays shown, and the design keeps its placements.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make every pending occurrence move the occurrence's placement, and save every moving joint's\ncurrent values for Revert Position. The exploded view is shown, never captured: it stays\nshown, and the design keeps its placements.",
  "title": "CapturePositionParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.capture\_position\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` captured ` | ` integer ` | Yes | How many pending moves became the occurrences' placements. | minimum: ` 0 `; format: ` "uint" ` |
| ` joints ` | ` integer ` | Yes | How many joints had their current values saved, for Revert Position to put back. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.capture_position` returns.",
  "properties": {
    "captured": {
      "description": "How many pending moves became the occurrences' placements.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joints": {
      "description": "How many joints had their current values saved, for Revert Position to put back.",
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
    "captured",
    "joints"
  ],
  "title": "CapturePositionResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
keeps pending occurrence moves and saves every moving joint's values → captured, joints
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "capture",
  "id": "component.capture_position",
  "label": "Capture Position",
  "panel": "POSITION",
  "params": "keeps pending occurrence moves and saves every moving joint's values → captured, joints",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/component.capture_position.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/component.capture_position.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.capture_position.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.capture_position.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.capture_position.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/component.capture_position.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.capture_position.md) | unchanged | input: modified, output: modified |
| [0.49.0](../../0.49.0/commands/component.capture_position.md) | unchanged | unchanged |
| 0.48.1 (current) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.capture_position.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.capture_position.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.capture_position.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
