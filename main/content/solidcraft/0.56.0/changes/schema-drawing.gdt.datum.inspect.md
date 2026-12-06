{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.gdt.datum.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.gdt.datum.inspect.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.gdt.datum.inspect.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingDatumFeatureId": {
        "description": "datum feature id, in lowercase Crockford base32",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "datum": {
        "$ref": "#/$defs/DrawingDatumFeatureId"
      }
    },
    "required": [
      "datum"
    ],
    "title": "DatumParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "attention": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "datum": {
        "type": "string"
      },
      "dry_run": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "frames": {
        "description": "The frames that name its letters.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "letters": {
        "type": "string"
      },
      "record": true,
      "status": {
        "type": "string"
      },
      "view": {
        "type": "string"
      }
    },
    "required": [
      "datum",
      "view",
      "record",
      "letters",
      "status"
    ],
    "title": "DatumResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
