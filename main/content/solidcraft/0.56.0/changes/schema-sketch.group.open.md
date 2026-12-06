{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.group.open — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.group.open.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.group.open.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "SketchTarget": {
        "anyOf": [
          {
            "minimum": 0,
            "type": "integer"
          },
          {
            "type": "string"
          }
        ],
        "description": "The sketch: its feature id or its name (default: the one being edited)."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Open a group to edit its contents in place, without ungrouping it: it stays where it is (its\naxis, and everything outside it, is held where it is while it is open), the constraints it\nholds drive again, and its curves can be changed with every sketch tool. Curves drawn while\nit is open join it when it closes. Another open group is closed first.",
    "properties": {
      "group": {
        "description": "The group's id.",
        "type": "string"
      },
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SketchTarget"
          },
          {
            "type": "null"
          }
        ],
        "description": "The sketch: its feature id or name. Default: the one being edited."
      }
    },
    "required": [
      "group"
    ],
    "title": "GroupOpenParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.group.open` returns.",
    "properties": {
      "closed": {
        "description": "The id of the group that was open before and was closed first.",
        "type": [
          "string",
          "null"
        ]
      },
      "dropped": {
        "description": "The ids of the constraints it held that did not hold where the geometry is (a turned\ngroup's horizontals, a resized group's dimensions driven by parameters), and were removed.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "group": {
        "description": "The id of the group now open.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "restored": {
        "description": "The ids of the constraints it held that drive again.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "group",
      "restored",
      "dropped",
      "sketch"
    ],
    "title": "GroupOpenResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
