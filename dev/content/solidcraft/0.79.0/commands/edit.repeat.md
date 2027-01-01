{
  "referenceBackend": "solidcraft",
  "referenceCategory": "edit",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "edit.repeat",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/edit.repeat.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/edit.repeat.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/edit.repeat.json)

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
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
