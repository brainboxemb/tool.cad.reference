{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "drawing.center_mark.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-drawing.center_mark.edit.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.center_mark.edit.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingCentreMarkId": {
        "description": "Centre mark id, in lowercase Crockford base32",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "mark": {
        "$ref": "#/$defs/DrawingCentreMarkId"
      },
      "overshoot_mm": {
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "mark",
      "overshoot_mm"
    ],
    "title": "EditParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "changed": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "mark": {
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "mark",
      "changed"
    ],
    "title": "ChangeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
