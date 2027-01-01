{
  "referenceBackend": "solidcraft",
  "referenceCategory": "edit",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "edit.undo",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/edit.undo.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/edit.undo.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/edit.undo.json)

## Input JSON Schema

\`edit.undo\` takes no parameters: it takes back the last step of the undo history.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`edit.undo` takes no parameters: it takes back the last step of the undo history.",
  "title": "UndoParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`edit.undo\` returns. With nothing to undo it is refused.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` undone ` | ` string ` | Yes | The name of the step taken back, as the undo history labels it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` undone_steps ` | ` integer \| null ` | No | How many commands this one step took back, when it grouped more than one (an agent chat message's changes, grouped when the message ended or the tab changed; Move/Copy). \`edit.redo\` puts them all back. | minimum: ` 0 `; format: ` "uint" ` |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `edit.undo` returns. With nothing to undo it is refused.",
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
    "undone": {
      "description": "The name of the step taken back, as the undo history labels it.",
      "type": "string"
    },
    "undone_steps": {
      "description": "How many commands this one step took back, when it grouped more than one (an agent chat\nmessage's changes, grouped when the message ended or the tab changed; Move/Copy).\n`edit.redo` puts them all back.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "undone"
  ],
  "title": "UndoResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → undone: the undo history's label of the step taken back; undone_steps?: how many commands that one step took back, when it grouped more than one. Takes back the latest step of the drawing open when it has focus, otherwise of the model; with a sketch of the model open and nothing done in it, closes the sketch instead (undone: Edit Sketch). Refused with nothing to undo
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "undo",
  "id": "edit.undo",
  "label": "Undo",
  "panel": "",
  "params": "no parameters → undone: the undo history's label of the step taken back; undone_steps?: how many commands that one step took back, when it grouped more than one. Takes back the latest step of the drawing open when it has focus, otherwise of the model; with a sketch of the model open and nothing done in it, closes the sketch instead (undone: Edit Sketch). Refused with nothing to undo",
  "ribbon": [],
  "shortcut": "Ctrl+Z",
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
| 0.61.0 | unchanged | output: modified |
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
