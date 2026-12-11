{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.symbol.delete",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.symbol.delete.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.symbol.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.symbol.delete.json)

## Input JSON Schema

What \`drawing.symbol.delete\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` symbol ` | [` DrawingSymbolId `](#input-json-schema-type-drawingsymbolid) | Yes |  |  |
| ` placements ` | [` PlacementsParam `](#input-json-schema-type-placementsparam) \| ` null ` | No | \`delete\` to delete its placements with it; without it, a placed symbol is refused. |  |


### Structure: ` placements `

- ` anyOf 1 ` — [` PlacementsParam `](#input-json-schema-type-placementsparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type DrawingSymbolId

` string `

A symbol's id: 13 characters of lowercase Crockford base32.


#### Input JSON Schema type PlacementsParam

` string `

What becomes of a deleted symbol's placements. enum: ` ["delete"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingSymbolId": {
      "description": "A symbol's id: 13 characters of lowercase Crockford base32.",
      "type": "string"
    },
    "PlacementsParam": {
      "description": "What becomes of a deleted symbol's placements.",
      "enum": [
        "delete"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.symbol.delete` takes.",
  "properties": {
    "placements": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlacementsParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "`delete` to delete its placements with it; without it, a placed symbol is refused."
    },
    "symbol": {
      "$ref": "#/$defs/DrawingSymbolId"
    }
  },
  "required": [
    "symbol"
  ],
  "title": "DeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.symbol.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` placements ` | ` array ` of (` string `) | Yes | Its placements, deleted with it. |  |
| ` symbol ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` placements `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.symbol.delete` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "placements": {
      "description": "Its placements, deleted with it.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "symbol": {
      "type": "string"
    }
  },
  "required": [
    "symbol",
    "placements"
  ],
  "title": "DeleteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
symbol: its id; placements?: delete, to delete its placements with it (a placed symbol is refused without it, naming them) → {symbol, placements: [the ids that went]}. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "delete",
  "id": "drawing.symbol.delete",
  "label": "Delete Symbol",
  "panel": "",
  "params": "symbol: its id; placements?: delete, to delete its placements with it (a placed symbol is refused without it, naming them) → {symbol, placements: [the ids that went]}. One undo step; no model is evaluated.",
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
| [0.57.0](../../0.57.0/commands/drawing.symbol.delete.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.symbol.delete.md) | metadata changed | input: modified, output: modified |
| [0.54.1](../../0.54.1/commands/drawing.symbol.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.symbol.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.symbol.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.symbol.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.symbol.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.symbol.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.symbol.delete.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
