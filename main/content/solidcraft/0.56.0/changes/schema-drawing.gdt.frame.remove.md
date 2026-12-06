{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.gdt.frame.remove — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.gdt.frame.remove.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.gdt.frame.remove.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingFeatureFrameId": {
        "description": "feature control frame id, in lowercase Crockford base32",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "frame": {
        "$ref": "#/$defs/DrawingFeatureFrameId"
      }
    },
    "required": [
      "frame"
    ],
    "title": "FrameParams",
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
      "dry_run": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "id": {
        "description": "The frame or datum feature changed or removed.",
        "type": "string"
      },
      "needs_attention": {
        "description": "Frames that now need attention because of the change: a datum letter they name is gone, or\nthe standard refuses their grammar.",
        "items": {
          "type": "string"
        },
        "type": "array"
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
