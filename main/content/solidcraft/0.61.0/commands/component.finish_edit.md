{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "component.finish_edit",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/component.finish_edit.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/component.finish_edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/component.finish_edit.json)

## Input JSON Schema

Finish editing a linked component's design in place. In the app window: go back to the assembly around it, which reads the link again, and close the part's tab when the edit opened it. It fails while the part has unsaved changes (save it first) or something is open in it; asked while the part's agent is in its turn, it finishes once the turn ends (\`queued\`). Outside the window nothing is edited in place, so nothing changes.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Finish editing a linked component's design in place. In the app window: go back to the\nassembly around it, which reads the link again, and close the part's tab when the edit opened\nit. It fails while the part has unsaved changes (save it first) or something is open in it;\nasked while the part's agent is in its turn, it finishes once the turn ends (`queued`). Outside the window\nnothing is edited in place, so nothing changes.",
  "title": "FinishEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.finish\_edit\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` queued ` | ` boolean ` | No | In the app window, asked while the part's agent is in its turn: the edit finishes once the turn ends (Stop cancels it). |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `component.finish_edit` returns.",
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
    "queued": {
      "description": "In the app window, asked while the part's agent is in its turn: the edit finishes once the\nturn ends (Stop cancels it).",
      "type": "boolean"
    }
  },
  "title": "FinishEditResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → in the app window: go back from the linked design edited in place to its assembly, which reads it again; fails while the design has unsaved changes (run file.save first) or something is open in it; asked during the agent's turn it finishes once the turn ends (queued: true); elsewhere nothing changes
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "finish_edit",
  "id": "component.finish_edit",
  "label": "Finish Edit",
  "panel": "",
  "params": "no parameters → in the app window: go back from the linked design edited in place to its assembly, which reads it again; fails while the design has unsaved changes (run file.save first) or something is open in it; asked during the agent's turn it finishes once the turn ends (queued: true); elsewhere nothing changes",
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
| [0.57.0](../../0.57.0/commands/component.finish_edit.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.finish_edit.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.finish_edit.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.finish_edit.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.finish_edit.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.finish_edit.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.finish_edit.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.finish_edit.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.finish_edit.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.finish_edit.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.finish_edit.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
