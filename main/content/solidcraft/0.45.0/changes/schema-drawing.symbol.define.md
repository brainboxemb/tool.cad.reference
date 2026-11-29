{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.symbol.define — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.symbol.define.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.symbol.define.md)

## Native metadata

```json
{
  "input": {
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
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "A symbol as the drawing has it.",
    "properties": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
