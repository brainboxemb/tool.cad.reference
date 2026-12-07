{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "drawing.open_file — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-drawing.open_file.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.open_file.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Open a drawing file on this design, the design it draws: the drawing opens, and saving the\ndesign writes it back to its own file.",
    "properties": {
      "path": {
        "description": "The drawing file: a `.scdwg` path, at most 4096 bytes long.",
        "type": "string"
      }
    },
    "required": [
      "path"
    ],
    "title": "OpenFileParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.open_file` returns, and `doc.open` with a drawing file as `drawing_file`.",
    "properties": {
      "design": {
        "description": "The design file it draws.",
        "type": "string"
      },
      "drawing": {
        "description": "The drawing's id in the design, now the drawing open.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "description": "The drawing's name.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "description": "The drawing file.",
        "type": "string"
      }
    },
    "required": [
      "path",
      "drawing",
      "name",
      "design"
    ],
    "title": "OpenFileResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
