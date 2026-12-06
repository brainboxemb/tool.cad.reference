{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.group.ungroup — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.group.ungroup.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.group.ungroup.md)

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
    "description": "Turn a group back into plain geometry, its axis staying as a plain construction line. Its\nheld constraints that hold where the geometry is now drive again, a free group's dimensions\nthat are plain numbers first scaled to its size; the others are removed.",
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
    "title": "UngroupParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.group.ungroup` returns.",
    "properties": {
      "curves": {
        "description": "The ids of the curves that were the group's members.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "dropped": {
        "description": "The ids of the held constraints that did not hold where the geometry is now (a turned\ngroup's horizontals, a resized group's dimensions driven by parameters), and were removed.",
        "items": {
          "type": "string"
        },
        "type": "array"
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
      "restored": {
        "description": "The ids of the held constraints that drive again: they hold where the geometry is now.",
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
      "curves",
      "restored",
      "dropped",
      "sketch"
    ],
    "title": "UngroupResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
