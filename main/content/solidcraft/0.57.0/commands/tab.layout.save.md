{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tab",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "tab.layout.save",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/tab.layout.save.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/tab.layout.save.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/tab.layout.save.json)

## Input JSON Schema

Save, apply or remove a layout by name. The checked request is also the reply.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | 1 to 64 characters after trimming, without control characters. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Save, apply or remove a layout by name. The checked request is also the reply.",
  "properties": {
    "name": {
      "description": "1 to 64 characters after trimming, without control characters.",
      "type": "string"
    }
  },
  "required": [
    "name"
  ],
  "title": "TabLayoutNameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Save, apply or remove a layout by name. The checked request is also the reply.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | 1 to 64 characters after trimming, without control characters. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Save, apply or remove a layout by name. The checked request is also the reply.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "1 to 64 characters after trimming, without control characters.",
      "type": "string"
    }
  },
  "required": [
    "name"
  ],
  "title": "TabLayoutNameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name: 1 to 64 characters after trimming, no control characters → name; saves the current window setup for reuse with any design
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "save",
  "id": "tab.layout.save",
  "label": "Save View Layout",
  "panel": "",
  "params": "name: 1 to 64 characters after trimming, no control characters → name; saves the current window setup for reuse with any design",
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
| [0.61.0](../../0.61.0/commands/tab.layout.save.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/tab.layout.save.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/tab.layout.save.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/tab.layout.save.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/tab.layout.save.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/tab.layout.save.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/tab.layout.save.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/tab.layout.save.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
