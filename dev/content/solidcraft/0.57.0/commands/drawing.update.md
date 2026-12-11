{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.update",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.update.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.update.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.update.json)

## Input JSON Schema

Lets the drawing open draw from the model as it is now. It takes nothing.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Lets the drawing open draw from the model as it is now. It takes nothing.",
  "title": "DrawingUpdateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.update\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` waiting ` | ` integer ` | Yes | How many views wait to be drawn on the sheet page. For a deferred drawing a command that reads their sheet draws them too; an automatic drawing's scenes and exports draw from the model at once and leave this as it is. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.update` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "waiting": {
      "description": "How many views wait to be drawn on the sheet page. For a deferred drawing a command that reads\ntheir sheet draws them too; an automatic drawing's scenes and exports draw from the model at\nonce and leave this as it is.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "waiting"
  ],
  "title": "DrawingUpdateResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ {waiting}: a deferred drawing's views may draw from the model as it is now, until that moves on; waiting: how many are out of date until they are drawn. Nothing is drawn here: the sheet page draws them, and for a deferred drawing so do drawing.scene and an export of their sheet. A drawing that isn't deferred follows the model already: its scenes and exports draw from the model at once, and waiting counts only what the sheet page hasn't drawn yet.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "update",
  "id": "drawing.update",
  "label": "Update Drawing",
  "panel": "",
  "params": "→ {waiting}: a deferred drawing's views may draw from the model as it is now, until that moves on; waiting: how many are out of date until they are drawn. Nothing is drawn here: the sheet page draws them, and for a deferred drawing so do drawing.scene and an export of their sheet. A drawing that isn't deferred follows the model already: its scenes and exports draw from the model at once, and waiting counts only what the sheet page hasn't drawn yet.",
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
| [0.61.0](../../0.61.0/commands/drawing.update.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.update.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.update.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.update.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.update.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.update.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.update.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.update.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.update.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
