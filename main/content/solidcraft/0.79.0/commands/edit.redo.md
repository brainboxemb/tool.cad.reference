{
  "referenceBackend": "solidcraft",
  "referenceCategory": "edit",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "edit.redo",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/edit.redo.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/edit.redo.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/edit.redo.json)

## Input JSON Schema

\`edit.redo\` takes no parameters: it does again the last step undone.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`edit.redo` takes no parameters: it does again the last step undone.",
  "title": "RedoParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`edit.redo\` returns. With nothing to redo it is refused.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` redone ` | ` string ` | Yes | The name of the step done again, as the undo history labels it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` redone_steps ` | ` integer \| null ` | No | How many commands this one step did again, when it grouped more than one (an agent chat message's changes, grouped when the message ended or the tab changed; Move/Copy). | minimum: ` 0 `; format: ` "uint" ` |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `edit.redo` returns. With nothing to redo it is refused.",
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
    "redone": {
      "description": "The name of the step done again, as the undo history labels it.",
      "type": "string"
    },
    "redone_steps": {
      "description": "How many commands this one step did again, when it grouped more than one (an agent chat\nmessage's changes, grouped when the message ended or the tab changed; Move/Copy).",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "redone"
  ],
  "title": "RedoResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → redone: the undo history's label of the step done again; redone_steps?: how many commands that one step did again, when it grouped more than one. Does again the latest step undone in the drawing open when it has focus, otherwise in the model. Refused with nothing to redo
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "redo",
  "id": "edit.redo",
  "label": "Redo",
  "panel": "",
  "params": "no parameters → redone: the undo history's label of the step done again; redone_steps?: how many commands that one step did again, when it grouped more than one. Does again the latest step undone in the drawing open when it has focus, otherwise in the model. Refused with nothing to redo",
  "ribbon": [],
  "shortcut": "Ctrl+Y",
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
