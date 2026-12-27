{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "sketch.snap.previous — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-sketch.snap.previous.html"
}

**Added** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.snap.previous.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`sketch.snap.next` and `sketch.snap.previous` take no parameters.",
    "title": "SnapStepParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.snap.next` and `sketch.snap.previous` return. The window moves the snap of the\npoint being placed `step` places along what lies near the cursor; the design is not changed\nand nothing is added to undo.",
    "properties": {
      "created": {
        "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
        "properties": {
          "constraints": {
            "description": "Constraint ids, dimensions not among them.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "curves": {
            "description": "Curve ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "dimensions": {
            "description": "Dimension ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "points": {
            "description": "Point ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "wires": {
            "description": "The ids of 3D curves, when the command made any.",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "points",
          "curves",
          "constraints",
          "dimensions"
        ],
        "type": "object"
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
      "step": {
        "description": "1: the next element, further from the cursor; -1: the one before.",
        "format": "int8",
        "maximum": 127,
        "minimum": -128,
        "type": "integer"
      }
    },
    "required": [
      "step"
    ],
    "title": "SnapStep",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
