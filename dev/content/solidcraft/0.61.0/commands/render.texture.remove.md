{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.texture.remove",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.texture.remove.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.texture.remove.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.texture.remove.json)

Remove Embedded Surface Image

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sha256 ` | ` string ` | Yes |  |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "sha256": {
      "type": "string"
    }
  },
  "required": [
    "sha256"
  ],
  "title": "RemoveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` removed ` | ` boolean ` | Yes |  |  |
| ` sha256 ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "removed": {
      "type": "boolean"
    },
    "sha256": {
      "type": "string"
    }
  },
  "required": [
    "sha256",
    "removed"
  ],
  "title": "RemoveResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sha256: exact embedded image digest. Refuses while any saved setup uses the image, listing its users. Removing an unused image is one undo step.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "render.texture.remove",
  "label": "Remove Embedded Surface Image",
  "panel": "",
  "params": "sha256: exact embedded image digest. Refuses while any saved setup uses the image, listing its users. Removing an unused image is one undo step.",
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
| [0.57.0](../../0.57.0/commands/render.texture.remove.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.texture.remove.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.texture.remove.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.texture.remove.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.texture.remove.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.texture.remove.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.texture.remove.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.texture.remove.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.texture.remove.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.texture.remove.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.texture.remove.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
