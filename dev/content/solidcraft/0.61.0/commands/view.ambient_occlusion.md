{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.ambient_occlusion",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.ambient_occlusion.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.ambient_occlusion.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.ambient_occlusion.json)

## Input JSON Schema

\`view.ambient\_occlusion\`: soft contact shading in the GPU viewport, on or off. A display setting the app keeps; the design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes | True turns it on, false off. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.ambient_occlusion`: soft contact shading in the GPU viewport, on or off. A display\nsetting the app keeps; the design is not changed.",
  "properties": {
    "enabled": {
      "description": "True turns it on, false off.",
      "type": "boolean"
    }
  },
  "required": [
    "enabled"
  ],
  "title": "AmbientOcclusionParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.ambient\_occlusion\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes | Whether it is on now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.ambient_occlusion` returns.",
  "properties": {
    "enabled": {
      "description": "Whether it is on now.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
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
    "enabled"
  ],
  "title": "AmbientOcclusionResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
enabled: bool → enabled; apply soft contact shading in the GPU viewport
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "view.ambient_occlusion",
  "label": "Ambient Occlusion",
  "panel": "",
  "params": "enabled: bool → enabled; apply soft contact shading in the GPU viewport",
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
| [0.57.0](../../0.57.0/commands/view.ambient_occlusion.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.ambient_occlusion.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.ambient_occlusion.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.ambient_occlusion.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.ambient_occlusion.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.ambient_occlusion.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.ambient_occlusion.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.ambient_occlusion.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.ambient_occlusion.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.ambient_occlusion.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.ambient_occlusion.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
