{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.render_live",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.render_live.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.render_live.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.render_live.json)

## Input JSON Schema

Pause or resume the current document's live Render preview without saving a setup.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` paused ` | ` boolean ` | Yes | True pauses refinement; false resumes it using the current visual settings. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Pause or resume the current document's live Render preview without saving a setup.",
  "properties": {
    "paused": {
      "description": "True pauses refinement; false resumes it using the current visual settings.",
      "type": "boolean"
    }
  },
  "required": [
    "paused"
  ],
  "title": "RenderLive",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Pause or resume the current document's live Render preview without saving a setup.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` paused ` | ` boolean ` | Yes | True pauses refinement; false resumes it using the current visual settings. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Pause or resume the current document's live Render preview without saving a setup.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "paused": {
      "description": "True pauses refinement; false resumes it using the current visual settings.",
      "type": "boolean"
    }
  },
  "required": [
    "paused"
  ],
  "title": "RenderLive",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
paused: bool → {paused}; pause or resume this document's live Render preview; headless validation only, never saves settings or changes a final image
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "render_image",
  "id": "view.render_live",
  "label": "Pause or Resume Live Render",
  "panel": "",
  "params": "paused: bool → {paused}; pause or resume this document's live Render preview; headless validation only, never saves settings or changes a final image",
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
| [0.57.0](../../0.57.0/commands/view.render_live.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.render_live.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.render_live.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.render_live.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.render_live.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.render_live.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.render_live.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.render_live.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.render_live.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.render_live.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.render_live.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
