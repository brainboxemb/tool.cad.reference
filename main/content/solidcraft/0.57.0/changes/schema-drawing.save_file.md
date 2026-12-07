{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "drawing.save_file — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-drawing.save_file.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.save_file.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Keep a drawing of this design in a drawing file of its own: write it there, and from then on\nsaving the design writes it to that file instead of into the design's own file.",
    "properties": {
      "drawing": {
        "default": null,
        "description": "The drawing, by id or name (`drawing.list`). Default: the drawing open.",
        "type": [
          "string",
          "null"
        ]
      },
      "path": {
        "description": "The drawing file to write: a `.scdwg` path, at most 4096 bytes long.",
        "type": "string"
      }
    },
    "required": [
      "path"
    ],
    "title": "SaveFileParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.save_file` returns.",
    "properties": {
      "bytes": {
        "description": "How many bytes it holds.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "design": {
        "description": "The design file it draws.",
        "type": "string"
      },
      "drawing": {
        "description": "The drawing's id.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "moved_out": {
        "description": "The drawing was in the design's own file until now: that file keeps it until the design is\nsaved again, which leaves it out.",
        "type": "boolean"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "description": "The drawing file written.",
        "type": "string"
      }
    },
    "required": [
      "path",
      "bytes",
      "drawing",
      "design"
    ],
    "title": "SaveFileResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
