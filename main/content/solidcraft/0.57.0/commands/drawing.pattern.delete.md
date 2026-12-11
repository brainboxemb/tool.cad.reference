{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.pattern.delete",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.pattern.delete.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.pattern.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.pattern.delete.json)

Delete Fill Pattern

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` pattern ` | ` string ` | Yes |  |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "pattern": {
      "type": "string"
    }
  },
  "required": [
    "pattern"
  ],
  "title": "PatternId",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drawing ` | ` string ` | Yes |  |  |
| ` pattern ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "drawing": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "pattern": {
      "type": "string"
    }
  },
  "required": [
    "drawing",
    "pattern"
  ],
  "title": "DeletedPattern",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
pattern: exact pattern id. Refuses while any fill references it. Removes an unused snapshot in one drawing undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "delete",
  "id": "drawing.pattern.delete",
  "label": "Delete Fill Pattern",
  "panel": "",
  "params": "pattern: exact pattern id. Refuses while any fill references it. Removes an unused snapshot in one drawing undo step.",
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
| [0.61.0](../../0.61.0/commands/drawing.pattern.delete.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.pattern.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.pattern.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.pattern.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.pattern.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.pattern.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.pattern.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.pattern.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.pattern.delete.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
