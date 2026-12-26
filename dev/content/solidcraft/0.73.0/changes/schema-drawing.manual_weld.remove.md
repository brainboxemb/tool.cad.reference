{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.manual_weld.remove — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.manual_weld.remove.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.manual_weld.remove.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingManualWeldAnnotationId": {
        "description": "weld annotation id, in lowercase Crockford base32",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "weld": {
        "$ref": "#/$defs/DrawingManualWeldAnnotationId"
      }
    },
    "required": [
      "weld"
    ],
    "title": "ManualWeldParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "attention": {
        "description": "Why it needs attention (for example `system_b` saved under an `asme_y14_5` profile).",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "changed": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "dry_run": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "id": {
        "description": "The weld annotation changed or removed.",
        "type": "string"
      }
    },
    "required": [
      "id",
      "changed"
    ],
    "title": "ChangeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
