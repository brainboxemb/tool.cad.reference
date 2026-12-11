{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.perspective",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.perspective.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.perspective.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.perspective.json)

## Input JSON Schema

\`view.perspective\`: draw the view in perspective or orthographic. A display setting the app keeps, not saved with the design; a sketch being edited is always drawn orthographic.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes | True draws the view in perspective, false orthographic. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.perspective`: draw the view in perspective or orthographic. A display setting the app\nkeeps, not saved with the design; a sketch being edited is always drawn orthographic.",
  "properties": {
    "enabled": {
      "description": "True draws the view in perspective, false orthographic.",
      "type": "boolean"
    }
  },
  "required": [
    "enabled"
  ],
  "title": "PerspectiveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.perspective\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes | Whether the view is drawn in perspective now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.perspective` returns.",
  "properties": {
    "enabled": {
      "description": "Whether the view is drawn in perspective now.",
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
  "title": "PerspectiveResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
enabled: bool → enabled; draw the view in perspective, or orthographic when false; a sketch being edited is always shown orthographic
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "perspective",
  "id": "view.perspective",
  "label": "Perspective view",
  "panel": "",
  "params": "enabled: bool → enabled; draw the view in perspective, or orthographic when false; a sketch being edited is always shown orthographic",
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
| [0.57.0](../../0.57.0/commands/view.perspective.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.perspective.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.perspective.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.perspective.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.perspective.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.perspective.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.perspective.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.perspective.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.perspective.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.perspective.md) | unchanged | input: introduced, output: introduced |
| [0.42.0](../../0.42.0/commands/view.perspective.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
