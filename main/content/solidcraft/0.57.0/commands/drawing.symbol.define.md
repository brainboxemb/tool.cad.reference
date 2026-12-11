{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.symbol.define",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.symbol.define.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.symbol.define.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.symbol.define.json)

## Input JSON Schema

What \`drawing.symbol.define\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | Its own among the drawing's symbols. |  |
| ` pieces ` | [` DrawingSymbolPieces `](#input-json-schema-type-drawingsymbolpieces) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingSymbolPieces

` array ` of (` object `)

A symbol's pieces, in mm from its insertion point: \{stroke: \{path: \[segments\], closed?, line: visible\|hidden\|centre\|thin\}\}, \{fill: \{path\}\} (a closed outline) or \{text: \{at: \[x, y\], content: \[\{text\} or \{field: \{source, key\}\}\], cap\_mm?, align?: left\|centre\|right\}\}. A segment is \{type: line, a, b\} or \{type: arc, center, radius, start, sweep\}, as a drawing saves it.

- ` Array item ` — ` object `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingSymbolPieces": {
      "description": "A symbol's pieces, in mm from its insertion point: {stroke: {path: [segments], closed?, line: visible|hidden|centre|thin}}, {fill: {path}} (a closed outline) or {text: {at: [x, y], content: [{text} or {field: {source, key}}], cap_mm?, align?: left|centre|right}}. A segment is {type: line, a, b} or {type: arc, center, radius, start, sweep}, as a drawing saves it.",
      "items": {
        "type": "object"
      },
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.symbol.define` takes.",
  "properties": {
    "name": {
      "description": "Its own among the drawing's symbols.",
      "type": "string"
    },
    "pieces": {
      "$ref": "#/$defs/DrawingSymbolPieces"
    }
  },
  "required": [
    "name",
    "pieces"
  ],
  "title": "DefineParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A symbol as the drawing has it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` prompts ` | ` array ` of (` string `) | Yes | The keys its texts prompt for, sorted: what a placement answers. |  |
| ` record ` | ` not specified ` | Yes | The record, as the drawing saves it. |  |
| ` symbol ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` prompts `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A symbol as the drawing has it.",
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
    "prompts": {
      "description": "The keys its texts prompt for, sorted: what a placement answers.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "record": {
      "description": "The record, as the drawing saves it."
    },
    "symbol": {
      "type": "string"
    }
  },
  "required": [
    "symbol",
    "record",
    "prompts"
  ],
  "title": "SymbolResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name: its own among the drawing's symbols; pieces: [{stroke: {path: [segments], closed?, line: visible|hidden|centre|thin}}, {fill: {path}} or {text: {at: [x, y], content: [{text} or {field: {source: drawing|sheet|component|revision|prompt, key}}], cap_mm?: 0.5..100, align?: left|centre|right}}], 1 to 1000 of them, at most 64 texts, in mm from its insertion point (at most 5000 mm from it); a segment is {type: line, a, b} or {type: arc, center, radius, start, sweep}, as a drawing saves it → {symbol, record, prompts: [keys] each placement answers}. A stroke's width and dashes come from the sheet's line group. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.symbol.define",
  "label": "Define Symbol",
  "panel": "",
  "params": "name: its own among the drawing's symbols; pieces: [{stroke: {path: [segments], closed?, line: visible|hidden|centre|thin}}, {fill: {path}} or {text: {at: [x, y], content: [{text} or {field: {source: drawing|sheet|component|revision|prompt, key}}], cap_mm?: 0.5..100, align?: left|centre|right}}], 1 to 1000 of them, at most 64 texts, in mm from its insertion point (at most 5000 mm from it); a segment is {type: line, a, b} or {type: arc, center, radius, start, sweep}, as a drawing saves it → {symbol, record, prompts: [keys] each placement answers}. A stroke's width and dashes come from the sheet's line group. One undo step; no model is evaluated.",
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
| [0.61.0](../../0.61.0/commands/drawing.symbol.define.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.symbol.define.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.symbol.define.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.symbol.define.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.symbol.define.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.symbol.define.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.symbol.define.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.symbol.define.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.symbol.define.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
