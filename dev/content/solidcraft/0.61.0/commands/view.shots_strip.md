{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.shots_strip",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.shots_strip.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.shots_strip.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.shots_strip.json)

## Input JSON Schema

Show or hide one of the Render window's two panels: the Inspector (\`view.render\_inspector\`) or the Shots strip (\`view.shots\_strip\`). Both read the one flag the same way, so one contract describes both calls. Unlike the viewport toggles below, neither command has a toggle form: the flag is required, and the schema says so.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` visible ` | ` boolean ` | Yes | True shows the panel, false hides it. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show or hide one of the Render window's two panels: the Inspector (`view.render_inspector`) or\nthe Shots strip (`view.shots_strip`). Both read the one flag the same way, so one contract\ndescribes both calls. Unlike the viewport toggles below, neither command has a toggle form: the\nflag is required, and the schema says so.",
  "properties": {
    "visible": {
      "description": "True shows the panel, false hides it.",
      "type": "boolean"
    }
  },
  "required": [
    "visible"
  ],
  "title": "RenderPanelVisibilityParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the two Render window panels answer: the flag they were given. The window applies it; it is per-document UI state and never saved with the design.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` visible ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the two Render window panels answer: the flag they were given. The window applies it; it is\nper-document UI state and never saved with the design.",
  "properties": {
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
    },
    "visible": {
      "type": "boolean"
    }
  },
  "required": [
    "visible"
  ],
  "title": "RenderPanelVisibilityResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
visible: bool → {visible}; Render Shots strip UI preference. Headless echo only, no document edits or undo
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "camera",
  "id": "view.shots_strip",
  "label": "Shots Strip",
  "panel": "",
  "params": "visible: bool → {visible}; Render Shots strip UI preference. Headless echo only, no document edits or undo",
  "shortcut": null,
  "state": {
    "checked": false,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/view.shots_strip.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.shots_strip.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.shots_strip.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.shots_strip.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.shots_strip.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.shots_strip.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.shots_strip.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.shots_strip.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.shots_strip.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.shots_strip.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.shots_strip.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
