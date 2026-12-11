{
  "referenceBackend": "solidcraft",
  "referenceCategory": "document",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "document.metadata",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/document.metadata.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/document.metadata.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/document.metadata.json)

## Input JSON Schema

Read the design's properties: its \`metadata\` object as saved, and SolidCraft's own design properties (project, part number, revision…) as text.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read the design's properties: its `metadata` object as saved, and SolidCraft's own design\nproperties (project, part number, revision…) as text.",
  "title": "MetadataParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`document.metadata\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` metadata ` | ` object ` | Yes | The design's metadata object as saved, other tools' keys included. |  |
| ` properties ` | ` object ` | Yes | Each of SolidCraft's design properties, by key: its text, or null when it is absent or not text. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `document.metadata` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "metadata": {
      "additionalProperties": true,
      "description": "The design's metadata object as saved, other tools' keys included.",
      "type": "object"
    },
    "properties": {
      "additionalProperties": true,
      "description": "Each of SolidCraft's design properties, by key: its text, or null when it is absent or\nnot text.",
      "type": "object"
    }
  },
  "required": [
    "metadata",
    "properties"
  ],
  "title": "MetadataResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ metadata: the design's metadata object as saved (other tools' keys too); properties: each of SolidCraft's design properties (project, part number, revision…), its text or null (absent, or not text)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "document.metadata",
  "label": "Design Properties",
  "panel": "",
  "params": "→ metadata: the design's metadata object as saved (other tools' keys too); properties: each of SolidCraft's design properties (project, part number, revision…), its text or null (absent, or not text)",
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
| [0.61.0](../../0.61.0/commands/document.metadata.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/document.metadata.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/document.metadata.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/document.metadata.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/document.metadata.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/document.metadata.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/document.metadata.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/document.metadata.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/document.metadata.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/document.metadata.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/document.metadata.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
