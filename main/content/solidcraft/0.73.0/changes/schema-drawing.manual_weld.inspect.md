{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.manual_weld.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.manual_weld.inspect.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.manual_weld.inspect.md)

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
        "description": "Why it needs attention, each in a sentence: its reference or a refused symbol.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "drawn_to": {
        "description": "The convention the sheet draws it in now, from the drawing's drafting profile:\n`iso2553_2019_a`, `iso2553_2019_b` or `aws_a2_4_2020`.",
        "type": "string"
      },
      "dry_run": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "record": true,
      "status": {
        "description": "Its reference's status: ok, lost, ambiguous, suppressed or failed.",
        "type": "string"
      },
      "text": {
        "description": "Semantic summary of the weld symbol, when valid.",
        "type": [
          "string",
          "null"
        ]
      },
      "view": {
        "type": "string"
      },
      "weld": {
        "type": "string"
      }
    },
    "required": [
      "weld",
      "view",
      "record",
      "drawn_to",
      "status"
    ],
    "title": "ManualWeldResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
