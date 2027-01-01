{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.symbol.placed.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.symbol.placed.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.symbol.placed.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.symbol.placed.edit.json)

## Input JSON Schema

What \`drawing.symbol.placed.edit\` takes: the placement, and what to change.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` placement ` | [` DrawingPlacedSymbolId `](#input-json-schema-type-drawingplacedsymbolid) | Yes |  |  |
| ` set ` | [` PlacedSet `](#input-json-schema-type-placedset) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingPlacedSymbolId

` string `

A placed symbol's id: 13 characters of lowercase Crockford base32.


#### Input JSON Schema type PlacedSet

` object `

What \`drawing.symbol.placed.edit\` changes, each only when given. The answers are replaced whole.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` number ` | No | In degrees. | format: ` "double" ` |
| ` answers ` | ` object ` | No |  |  |
| ` at ` | ` array ` of (` number `) | No |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` scale ` | ` number ` | No |  | format: ` "double" ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingPlacedSymbolId": {
      "description": "A placed symbol's id: 13 characters of lowercase Crockford base32.",
      "type": "string"
    },
    "PlacedSet": {
      "additionalProperties": false,
      "description": "What `drawing.symbol.placed.edit` changes, each only when given. The answers are replaced whole.",
      "properties": {
        "angle": {
          "description": "In degrees.",
          "format": "double",
          "type": "number"
        },
        "answers": {
          "additionalProperties": {
            "type": "string"
          },
          "type": "object"
        },
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "scale": {
          "format": "double",
          "type": "number"
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.symbol.placed.edit` takes: the placement, and what to change.",
  "properties": {
    "placement": {
      "$ref": "#/$defs/DrawingPlacedSymbolId"
    },
    "set": {
      "$ref": "#/$defs/PlacedSet"
    }
  },
  "required": [
    "placement",
    "set"
  ],
  "title": "PlacedEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.symbol.placed.edit\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes | The fields the edit changed. |  |
| ` placement ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.symbol.placed.edit` returns.",
  "properties": {
    "changed": {
      "description": "The fields the edit changed.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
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
    "placement": {
      "type": "string"
    }
  },
  "required": [
    "placement",
    "changed"
  ],
  "title": "PlacedEditResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
placement: its id; set: {at?: [x, y], scale?, angle?: degrees, answers?: all its answers} → {placement, changed: [fields]}. What it places and belongs to stays: to change them, place it again. One undo step, none when nothing changes; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.symbol.placed.edit",
  "label": "Edit Placed Symbol",
  "panel": "",
  "params": "placement: its id; set: {at?: [x, y], scale?, angle?: degrees, answers?: all its answers} → {placement, changed: [fields]}. What it places and belongs to stays: to change them, place it again. One undo step, none when nothing changes; no model is evaluated.",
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
