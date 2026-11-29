{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.template.save — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.template.save.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.template.save.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Write the drawing open as a template file: its sheets, borders, title blocks and the text typed\nover their cells, its projection, units, language and properties, and nothing it draws or\ndocuments.",
    "properties": {
      "path": {
        "description": "The file to write: a .json path, at most 4096 bytes long.",
        "type": "string"
      }
    },
    "required": [
      "path"
    ],
    "title": "TemplateSaveParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.template.save` returns.",
    "properties": {
      "bytes": {
        "description": "How many bytes it holds.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "description": "The file written.",
        "type": "string"
      }
    },
    "required": [
      "path",
      "bytes"
    ],
    "title": "TemplateSaveResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
