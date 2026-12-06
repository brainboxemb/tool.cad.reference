{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "select.parallel_edges — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-select.parallel_edges.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/select.parallel_edges.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Select every straight edge of a solid body that runs parallel to one straight edge of it (the\nedge itself included): four on a box. Directions are the edges' exact lines, never the mesh,\nand parallel means within a hundredth of a degree, either way along. `edge` is an edge index of\n`body`; both default to the selected edge, so the command runs with no parameters. A curved\nedge or a mesh body is refused. What it selects is `select.set`'s own reply. Not an undo step.",
    "properties": {
      "body": {
        "default": null,
        "description": "The name of a solid body in the design. Default: the body of the selected edge.",
        "type": [
          "string",
          "null"
        ]
      },
      "edge": {
        "default": null,
        "description": "The index of a straight edge of that body. Default: the selected edge.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "title": "ParallelEdgesParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `select.set` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "selected": {
        "description": "How many items are selected now.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "selected"
    ],
    "title": "SelectSetResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
