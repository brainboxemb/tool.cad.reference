{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.object.move — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.object.move.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.object.move.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.object.move` takes.",
    "properties": {
      "by_mm": {
        "description": "How far, `[x, y]` in millimetres of paper.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "labels": {
        "default": [],
        "description": "Views whose label moves, not the view itself.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "objects": {
        "description": "The things on the open drawing's sheets to move, by id: views, dimensions, notes (hole and\nhardware callouts too), balloons, feature control frames, datum features, tables, revision\ntags, placed symbols, images, and a view's label by its view's id with `labels`.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "objects",
      "by_mm"
    ],
    "title": "MoveParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "NotMoved": {
        "description": "One thing `drawing.object.move` left where it is, and why.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "object": {
            "type": "string"
          },
          "why": {
            "type": "string"
          }
        },
        "required": [
          "object",
          "why"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.object.move` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "moved": {
        "description": "What moved, by id: each one asked for, the views lined up with a moved view, and the labels\nasked for by their views' ids.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "not_moved": {
        "description": "What stayed: a centre mark or line sits on what it marks, a sheet sketch or fill moves by its\nsketch, a chain dimension's texts sit on its members, a thing that goes with a view moved too.",
        "items": {
          "$ref": "#/$defs/NotMoved"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "moved"
    ],
    "title": "MoveResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
