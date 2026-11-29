{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.title_block.logo — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.title_block.logo.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.title_block.logo.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.title_block.logo` takes.",
    "properties": {
      "cell": {
        "description": "A text cell's name in a sheet's title block.",
        "type": "string"
      },
      "file": {
        "description": "The PNG or JPEG file to show in place of the cell's text, or null for its text again. Its\nbytes are saved in the design and its path isn't.",
        "type": "string"
      },
      "sheets": {
        "default": null,
        "description": "The sheets, by id or name: every sheet whose block has the cell when not given.",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      }
    },
    "required": [
      "cell",
      "file"
    ],
    "title": "LogoParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.title_block.logo` returns.",
    "properties": {
      "image": {
        "description": "The image file the cell shows; null when it shows its text.",
        "type": [
          "string",
          "null"
        ]
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "sheets": {
        "description": "The sheets it set.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "sheets",
      "image"
    ],
    "title": "LogoResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
