{
  "referenceBackend": "solidcraft",
  "referenceCategory": "edit",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "edit.repeat",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/edit.repeat.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/edit.repeat.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/edit.repeat.json)

## Input JSON Schema

\`edit.repeat\` takes no parameters: it starts the last tool with its defaults.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`edit.repeat` takes no parameters: it starts the last tool with its defaults.",
  "title": "RepeatParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`edit.repeat\` returns: nothing. Called through the engine it is always refused, since only the app has a tool to start.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `edit.repeat` returns: nothing. Called through the engine it is always refused, since\nonly the app has a tool to start.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "title": "RepeatResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Starts the last tool or dialog started in the app again, with its defaults (a toolbar click, not a replay of its values). Only the app has a tool to start: called here it is refused, and changes nothing
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "redo",
  "id": "edit.repeat",
  "label": "Repeat Last Command",
  "panel": "",
  "params": "Starts the last tool or dialog started in the app again, with its defaults (a toolbar click, not a replay of its values). Only the app has a tool to start: called here it is refused, and changes nothing",
  "shortcut": "Shift+R",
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
| [0.57.0](../../0.57.0/commands/edit.repeat.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/edit.repeat.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/edit.repeat.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/edit.repeat.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/edit.repeat.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/edit.repeat.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/edit.repeat.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/edit.repeat.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/edit.repeat.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/edit.repeat.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/edit.repeat.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
