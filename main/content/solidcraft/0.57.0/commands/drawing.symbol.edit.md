{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.symbol.edit",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.symbol.edit.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.symbol.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.symbol.edit.json)

## Input JSON Schema

What \`drawing.symbol.edit\` takes: the symbol, and what to change.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` set ` | [` SymbolSet `](#input-json-schema-type-symbolset) | Yes |  |  |
| ` symbol ` | [` DrawingSymbolId `](#input-json-schema-type-drawingsymbolid) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingSymbolId

` string `

A symbol's id: 13 characters of lowercase Crockford base32.


#### Input JSON Schema type DrawingSymbolPieces

` array ` of (` object `)

A symbol's pieces, in mm from its insertion point: \{stroke: \{path: \[segments\], closed?, line: visible\|hidden\|centre\|thin\}\}, \{fill: \{path\}\} (a closed outline) or \{text: \{at: \[x, y\], content: \[\{text\} or \{field: \{source, key\}\}\], cap\_mm?, align?: left\|centre\|right\}\}. A segment is \{type: line, a, b\} or \{type: arc, center, radius, start, sweep\}, as a drawing saves it.

- ` Array item ` — ` object `

#### Input JSON Schema type SymbolSet

` object `

What \`drawing.symbol.edit\` changes, each only when given. The pieces are replaced whole.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | No |  |  |
| ` pieces ` | [` DrawingSymbolPieces `](#input-json-schema-type-drawingsymbolpieces) | No |  |  |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingSymbolId": {
      "description": "A symbol's id: 13 characters of lowercase Crockford base32.",
      "type": "string"
    },
    "DrawingSymbolPieces": {
      "description": "A symbol's pieces, in mm from its insertion point: {stroke: {path: [segments], closed?, line: visible|hidden|centre|thin}}, {fill: {path}} (a closed outline) or {text: {at: [x, y], content: [{text} or {field: {source, key}}], cap_mm?, align?: left|centre|right}}. A segment is {type: line, a, b} or {type: arc, center, radius, start, sweep}, as a drawing saves it.",
      "items": {
        "type": "object"
      },
      "type": "array"
    },
    "SymbolSet": {
      "additionalProperties": false,
      "description": "What `drawing.symbol.edit` changes, each only when given. The pieces are replaced whole.",
      "properties": {
        "name": {
          "type": "string"
        },
        "pieces": {
          "$ref": "#/$defs/DrawingSymbolPieces"
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.symbol.edit` takes: the symbol, and what to change.",
  "properties": {
    "set": {
      "$ref": "#/$defs/SymbolSet"
    },
    "symbol": {
      "$ref": "#/$defs/DrawingSymbolId"
    }
  },
  "required": [
    "symbol",
    "set"
  ],
  "title": "EditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.symbol.edit\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes | The fields the edit changed. |  |
| ` symbol ` | ` string ` | Yes |  |  |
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
  "description": "What `drawing.symbol.edit` returns.",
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
    "symbol": {
      "type": "string"
    }
  },
  "required": [
    "symbol",
    "changed"
  ],
  "title": "EditResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
symbol: its id; set: {name?, pieces?: all its pieces, as drawing.symbol.define takes them} → {symbol, changed: [fields]}. One undo step, none when nothing changes; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.symbol.edit",
  "label": "Edit Symbol",
  "panel": "",
  "params": "symbol: its id; set: {name?, pieces?: all its pieces, as drawing.symbol.define takes them} → {symbol, changed: [fields]}. One undo step, none when nothing changes; no model is evaluated.",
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
| [0.61.0](../../0.61.0/commands/drawing.symbol.edit.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.symbol.edit.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.symbol.edit.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.symbol.edit.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.symbol.edit.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.symbol.edit.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.symbol.edit.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.symbol.edit.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.symbol.edit.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
