{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.image.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.image.add.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.image.add.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.image.add` takes.",
    "properties": {
      "file": {
        "description": "The PNG or JPEG file to read. Its bytes are saved in the design and its path isn't.",
        "type": "string"
      },
      "rect_mm": {
        "description": "Where it sits, `[x0, y0, x1, y1]` in millimetres from the sheet's lower-left corner.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": "array"
      },
      "sheet": {
        "description": "The sheet it goes on, by id or name.",
        "type": "string"
      }
    },
    "required": [
      "sheet",
      "file",
      "rect_mm"
    ],
    "title": "AddParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.image.add` returns.",
    "properties": {
      "format": {
        "description": "`png` or `jpeg`.",
        "type": "string"
      },
      "image": {
        "description": "The placement's id.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "pixels": {
        "description": "Its width and height in pixels.",
        "items": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      }
    },
    "required": [
      "image",
      "format",
      "pixels"
    ],
    "title": "AddResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
