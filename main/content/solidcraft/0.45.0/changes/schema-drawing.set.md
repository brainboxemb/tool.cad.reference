{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.set.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.set.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "LineGroup": {
        "description": "An ISO 128 line group, by its wide line in millimetres.",
        "enum": [
          "0.25",
          "0.35",
          "0.5",
          "0.7",
          "1",
          "1.4",
          "2"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Change the open drawing's own settings: one undo step.",
    "properties": {
      "font": {
        "description": "The font family its text is set in, by name, never a file (\"\": the built-in font).",
        "type": "string"
      },
      "language": {
        "description": "Its content language, a BCP 47 tag.",
        "type": "string"
      },
      "line_group": {
        "$ref": "#/$defs/LineGroup",
        "description": "The ISO 128 line group its lines are drawn in; a sheet or a view may choose another."
      },
      "name": {
        "type": "string"
      },
      "projection": {
        "description": "Which every projected view follows.",
        "enum": [
          "first",
          "third"
        ],
        "type": "string"
      },
      "revision_numbering": {
        "additionalProperties": false,
        "description": "The number new revisions count from: rows already there stay as typed.",
        "properties": {
          "start": {
            "enum": [
              0,
              1
            ],
            "type": "integer"
          }
        },
        "required": [
          "start"
        ],
        "type": "object"
      },
      "units": {
        "description": "\"follow_model\" (the model's unit), or one length unit such as \"mm\".",
        "type": "string"
      },
      "updates": {
        "description": "When its views follow a changed model: automatic, or deferred (only on drawing.update).",
        "enum": [
          "automatic",
          "deferred"
        ],
        "type": "string"
      },
      "view_letters_reuse": {
        "description": "Whether a deleted view's letter is given again (true) or never (false).",
        "type": "boolean"
      }
    },
    "title": "DrawingSetParams",
    "type": "object"
  },
  "output": null
}
```

Native metadata comparison only; runtime compatibility is not verified.
