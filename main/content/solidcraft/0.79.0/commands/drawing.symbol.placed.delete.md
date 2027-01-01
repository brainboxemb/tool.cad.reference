{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.symbol.placed.delete",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.symbol.placed.delete.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.symbol.placed.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.symbol.placed.delete.json)

## Input JSON Schema

What \`drawing.symbol.placed.delete\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` placement ` | [` DrawingPlacedSymbolId `](#input-json-schema-type-drawingplacedsymbolid) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingPlacedSymbolId

` string `

A placed symbol's id: 13 characters of lowercase Crockford base32.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingPlacedSymbolId": {
      "description": "A placed symbol's id: 13 characters of lowercase Crockford base32.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.symbol.placed.delete` takes.",
  "properties": {
    "placement": {
      "$ref": "#/$defs/DrawingPlacedSymbolId"
    }
  },
  "required": [
    "placement"
  ],
  "title": "PlacedDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.symbol.placed.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` placement ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.symbol.placed.delete` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "placement": {
      "type": "string"
    }
  },
  "required": [
    "placement"
  ],
  "title": "PlacedDeleteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
placement: its id → {placement}. Its symbol stays. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "delete",
  "id": "drawing.symbol.placed.delete",
  "label": "Delete Placed Symbol",
  "panel": "",
  "params": "placement: its id → {placement}. Its symbol stays. One undo step; no model is evaluated.",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
