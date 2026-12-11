{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.note.delete",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.note.delete.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.note.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.note.delete.json)

## Input JSON Schema

What \`drawing.note.delete\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` note ` | [` DrawingNoteId `](#input-json-schema-type-drawingnoteid) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingNoteId

` string `

A note's id: 13 characters of lowercase Crockford base32.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingNoteId": {
      "description": "A note's id: 13 characters of lowercase Crockford base32.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.note.delete` takes.",
  "properties": {
    "note": {
      "$ref": "#/$defs/DrawingNoteId"
    }
  },
  "required": [
    "note"
  ],
  "title": "DeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.note.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` note ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.note.delete` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "note": {
      "type": "string"
    }
  },
  "required": [
    "note"
  ],
  "title": "DeleteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
note: its id → {note}. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "delete",
  "id": "drawing.note.delete",
  "label": "Delete Note",
  "panel": "",
  "params": "note: its id → {note}. One undo step; no model is evaluated.",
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
| [0.57.0](../../0.57.0/commands/drawing.note.delete.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.note.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.note.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.note.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.note.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.note.delete.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
