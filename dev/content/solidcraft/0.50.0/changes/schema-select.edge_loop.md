{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "select.edge_loop — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-select.edge_loop.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/select.edge_loop.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Select the closed loop of edges around a face that holds one edge (#18094): the edges of that\nface's boundary loop, read from the body's exact topology, not from its mesh. `body` and `edge`\nname the edge together; without them, the last selected edge. `face` says which of the edge's\nfaces gives the loop. Without it, a flat face comes before a curved one (a fillet or a hole's\nwall), then a face with more than one loop (the edge bounds a pocket, a hole or a boss on it),\nthen the face with the lowest index. The loop follows the face, so a vertex where three or more\nedges meet does not make the choice ambiguous. A mesh body has no edge loops and is refused.\nNot an undo step.",
    "properties": {
      "add": {
        "description": "Add the loop to the current selection instead of replacing it. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "body": {
        "description": "The name of a body in the design. Given with `edge`; default: the body of the last selected edge.",
        "type": [
          "string",
          "null"
        ]
      },
      "edge": {
        "description": "The index of an edge of that body. Given with `body`; default: the last selected edge.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "face": {
        "description": "The index of the face whose loop is selected: one of the edge's faces.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "title": "EdgeLoopParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `select.edge_loop` returns.",
    "properties": {
      "edges": {
        "description": "The loop's edges, in the order the loop runs, each once.",
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "face": {
        "description": "The face whose loop was selected.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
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
      "selected",
      "face",
      "edges"
    ],
    "title": "EdgeLoopResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
