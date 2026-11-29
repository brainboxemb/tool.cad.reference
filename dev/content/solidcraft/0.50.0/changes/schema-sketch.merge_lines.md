{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.merge_lines — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sketch.merge_lines.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.merge_lines.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "NameList": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 10000,
            "type": "array"
          }
        ],
        "description": "A name, or a list of names (at most 10000)."
      },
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
    "description": "Merge lines joined end to end on one straight line into one line.",
    "properties": {
      "curves": {
        "anyOf": [
          {
            "$ref": "#/$defs/NameList"
          },
          {
            "type": "null"
          }
        ],
        "description": "The lines, by id: at least two, joined end to end on one straight line. The first keeps\nits id and runs the whole length; the others go."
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
    "title": "MergeLinesParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Created": {
        "description": "What a command added to its sketch: the ids that the sketch has now and did not before.",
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
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.merge_lines` returns.",
    "properties": {
      "created": {
        "anyOf": [
          {
            "$ref": "#/$defs/Created"
          },
          {
            "type": "null"
          }
        ],
        "description": "Everything the call added to the sketch: `{points, curves, constraints, dimensions}`."
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "frames": {
        "description": "The Frame Members built on the run whose line lists now name the merged line instead, and\nthe Rotate steps that now turn it.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "line": {
        "description": "The id of the merged line: the first line given.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "removed": {
        "description": "The ids of the lines merged into it, now gone.",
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
      "line",
      "removed",
      "sketch"
    ],
    "title": "MergeLinesResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
