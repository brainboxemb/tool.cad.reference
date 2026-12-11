{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.auto_project",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.auto_project.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.auto_project.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.auto_project.json)

## Input JSON Schema

Choose whether a sketch created on a face projects that face's edges into it at once, or toggle the choice. A setting the session keeps: not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` value ` | ` boolean \| null ` | No | True to project, false not to. Default: the opposite of what it is now. Anything but true or false is read as left out. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Choose whether a sketch created on a face projects that face's edges into it at once, or\ntoggle the choice. A setting the session keeps: not an undo step.",
  "properties": {
    "value": {
      "default": null,
      "description": "True to project, false not to. Default: the opposite of what it is now. Anything but true\nor false is read as left out.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "AutoProjectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.auto\_project\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` auto_project ` | ` boolean ` | Yes | Whether a sketch created on a face projects its edges now. |  |
| ` created ` | ` not specified ` | No | What the command added to the sketch, as every sketch command reports it (the engine adds it): \`\{points, curves, constraints, dimensions\}\`, and \`wires\` when there are any. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.auto_project` returns.",
  "properties": {
    "auto_project": {
      "description": "Whether a sketch created on a face projects its edges now.",
      "type": "boolean"
    },
    "created": {
      "description": "What the command added to the sketch, as every sketch command reports it (the engine adds\nit): `{points, curves, constraints, dimensions}`, and `wires` when there are any."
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
    "auto_project"
  ],
  "title": "AutoProjectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
value?: bool (default toggles): project a face's edges when a sketch is created on it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "project",
  "id": "sketch.auto_project",
  "label": "Auto-Project Edges on Reference",
  "panel": "",
  "params": "value?: bool (default toggles): project a face's edges when a sketch is created on it",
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
| [0.57.0](../../0.57.0/commands/sketch.auto_project.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.auto_project.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.auto_project.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.auto_project.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.auto_project.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.auto_project.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.auto_project.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.auto_project.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.auto_project.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.auto_project.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.auto_project.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
