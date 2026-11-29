{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.symbol.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.symbol.edit.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.symbol.edit.md)

## Native metadata

```json
{
  "input": {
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
  },
  "output": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
