{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "select.boundary — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-select.boundary.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/select.boundary.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Select the edges round a set of faces (#18098), read from the body's exact topology, not from\nits mesh: the edges that bound exactly one face of the set. `body` and `faces` name the set;\n`body` alone means the whole body, whose boundary is its free edges (an open surface's rim; a\nclosed solid has none). Without either, the selected faces, or else the last selected body.\nThe boundary comes in closed loops, walked round the faces (two loops that only meet at a\nvertex are two). On a face set only the outer loops are selected unless `holes` is true: a\nloop is a hole when all its edges come from the faces' inner loops (a hole in a plate, the\nedge of an island the set leaves out), from the topology, not from geometry. Both rims of a\ntube are kept. A body's free edges are all selected. With `add`, an edge already selected\nstays as it was picked. A mesh body has no edge topology and is refused. Not an undo step.",
    "properties": {
      "add": {
        "description": "Add the edges to the current selection instead of replacing it. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "body": {
        "description": "The name of a body in the design. Default: the body of the selected faces, or the last selected body.",
        "type": [
          "string",
          "null"
        ]
      },
      "faces": {
        "description": "Face indices of that body; needs `body`. Default with `body`: every face, so its free edges.",
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "holes": {
        "description": "Also select the loops round holes and islands of a face set. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "BoundaryParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `select.boundary` returns.",
    "properties": {
      "body": {
        "description": "The body whose edges were selected.",
        "type": "string"
      },
      "edges": {
        "description": "The selected edges, loop by loop.",
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "holes_left": {
        "description": "How many loops were left out as holes (0 with `holes: true`).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "loops": {
        "description": "How many closed loops were selected.",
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
      "selected": {
        "description": "How many items are selected now.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "selected",
      "body",
      "edges",
      "loops",
      "holes_left"
    ],
    "title": "BoundaryResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
