{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "timeline.roll_to_start",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/timeline.roll_to_start.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/timeline.roll_to_start.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/timeline.roll_to_start.json)

## Input JSON Schema

\`timeline.step\_back\` and \`timeline.step\_forward\` take no parameters: the marker steps one feature from where it is now.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`timeline.step_back` and `timeline.step_forward` take no parameters: the marker steps one\nfeature from where it is now.",
  "title": "TimelineStepParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.rollback\` and \`timeline.roll\_to\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` features ` | ` integer ` | Yes | How many features the timeline holds. | minimum: ` 0 `; format: ` "uint" ` |
| ` marker ` | ` integer ` | Yes | How many features are active now (before the marker); all of them at the end. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.rollback` and `timeline.roll_to` return.",
  "properties": {
    "features": {
      "description": "How many features the timeline holds.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "marker": {
      "description": "How many features are active now (before the marker); all of them at the end.",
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
    "marker",
    "features"
  ],
  "title": "TimelineMarkerResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ marker: the marker to the start of the history, every feature rolled back; at the start of the history the marker stays
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rollback",
  "id": "timeline.roll_to_start",
  "label": "Roll History to Start",
  "panel": "",
  "params": "→ marker: the marker to the start of the history, every feature rolled back; at the start of the history the marker stays",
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
| [0.57.0](../../0.57.0/commands/timeline.roll_to_start.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/timeline.roll_to_start.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/timeline.roll_to_start.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/timeline.roll_to_start.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/timeline.roll_to_start.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/timeline.roll_to_start.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/timeline.roll_to_start.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
