{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.group.close — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.group.close.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.group.close.md)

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
    "description": "Close the group open for editing its contents: its new shape is captured into the same\ngroup, relative to its axis, which did not move. The curves drawn while it was open join it,\nand the constraints wholly inside it are held again.",
    "properties": {
      "group": {
        "default": null,
        "description": "The group's id. Default: the sketch's open group.",
        "type": [
          "string",
          "null"
        ]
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
    "title": "GroupCloseParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.group.close` returns.",
    "properties": {
      "added": {
        "description": "The ids of the curves drawn while it was open that became members.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "dof": {
        "description": "The sketch's degrees of freedom after the command.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "group": {
        "description": "The group's id.",
        "type": "string"
      },
      "held": {
        "description": "The ids of the constraints the group holds now.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "left_out": {
        "description": "The ids of the curves drawn while it was open that cannot be members (text, projected\ncurves, offset outputs, pattern geometry, curves of another group): they stay outside it.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "removed": {
        "description": "The group had no curve left, and went with its axis.",
        "type": "boolean"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "group",
      "held",
      "added",
      "dof",
      "sketch"
    ],
    "title": "GroupCloseResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
