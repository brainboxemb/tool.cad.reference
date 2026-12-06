{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.gdt.frame.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.gdt.frame.inspect.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.gdt.frame.inspect.md)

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
      "attention": {
        "description": "Why it needs attention, each in a sentence: its reference, a datum letter no datum feature\nhas, or a grammar its standard or pick refuses.",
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
      "frame": {
        "type": "string"
      },
      "record": true,
      "standard": {
        "type": "string"
      },
      "status": {
        "description": "Its reference's status: ok, lost, ambiguous, suppressed or failed.",
        "type": "string"
      },
      "text": {
        "description": "`⌖ | ⌀0.1Ⓜ | A | B`, when its grammar stands.",
        "type": [
          "string",
          "null"
        ]
      },
      "view": {
        "type": "string"
      }
    },
    "required": [
      "frame",
      "view",
      "record",
      "standard",
      "status"
    ],
    "title": "FrameResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
