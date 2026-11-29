{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "drawing.balloon.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-drawing.balloon.delete.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.balloon.delete.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingBalloonId": {
        "description": "A balloon's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.balloon.delete` takes.",
    "properties": {
      "balloon": {
        "$ref": "#/$defs/DrawingBalloonId"
      }
    },
    "required": [
      "balloon"
    ],
    "title": "DeleteParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.balloon.delete` returns.",
    "properties": {
      "balloon": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "balloon"
    ],
    "title": "DeleteResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
