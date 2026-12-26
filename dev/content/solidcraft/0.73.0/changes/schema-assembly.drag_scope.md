{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "assembly.drag_scope — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-assembly.drag_scope.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.drag_scope.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DragScope": {
        "description": "What a left drag on a part does: `assembly.drag_scope`'s `scope`.",
        "oneOf": [
          {
            "const": "assembly",
            "description": "Every joint on the part's chain moves (`joint.reach`'s `chain`).",
            "type": "string"
          },
          {
            "const": "subassembly",
            "description": "Only the joints inside the subassembly the part sits in move.",
            "type": "string"
          },
          {
            "const": "joint",
            "description": "Only the part's own joint moves.",
            "type": "string"
          },
          {
            "const": "none",
            "description": "No part moves: the drag selects with a rectangle.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`assembly.drag_scope`: what a left drag on a part does, in any workspace. A setting the window\nkeeps for the session; the design doesn't change.",
    "properties": {
      "scope": {
        "$ref": "#/$defs/DragScope",
        "description": "`assembly` (every joint on the part's chain moves), `subassembly` (only the joints inside\nthe subassembly it sits in), `joint` (only its own joint) or `none` (no part moves: the\ndrag selects with a rectangle)."
      }
    },
    "required": [
      "scope"
    ],
    "title": "DragScopeParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "DragScope": {
        "description": "What a left drag on a part does: `assembly.drag_scope`'s `scope`.",
        "oneOf": [
          {
            "const": "assembly",
            "description": "Every joint on the part's chain moves (`joint.reach`'s `chain`).",
            "type": "string"
          },
          {
            "const": "subassembly",
            "description": "Only the joints inside the subassembly the part sits in move.",
            "type": "string"
          },
          {
            "const": "joint",
            "description": "Only the part's own joint moves.",
            "type": "string"
          },
          {
            "const": "none",
            "description": "No part moves: the drag selects with a rectangle.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `assembly.drag_scope` returns: the scope now.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "scope": {
        "$ref": "#/$defs/DragScope"
      }
    },
    "required": [
      "scope"
    ],
    "title": "DragScopeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
