{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.balloon.delete",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.balloon.delete.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.balloon.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.balloon.delete.json)

## Input JSON Schema

What \`drawing.balloon.delete\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` balloon ` | [` DrawingBalloonId `](#input-json-schema-type-drawingballoonid) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingBalloonId

` string `

A balloon's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingBalloonId": {
      "description": "A balloon's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.balloon.delete` takes.",
  "properties": {
    "balloon": {
      "$ref": "#/$defs/DrawingBalloonId"
    }
  },
  "required": [
    "balloon"
  ],
  "title": "DeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.balloon.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` balloon ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.balloon.delete` returns.",
  "properties": {
    "balloon": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "balloon"
  ],
  "title": "DeleteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
balloon: its id → {balloon}. The part it numbered keeps its row in the parts list. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "delete",
  "id": "drawing.balloon.delete",
  "label": "Delete Balloon",
  "panel": "",
  "params": "balloon: its id → {balloon}. The part it numbered keeps its row in the parts list. One undo step; no model is evaluated.",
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
| [0.61.0](../../0.61.0/commands/drawing.balloon.delete.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.balloon.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.balloon.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.balloon.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.balloon.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.balloon.delete.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
