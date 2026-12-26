{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.center_marks.from_holes — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.center_marks.from_holes.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.center_marks.from_holes.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingDimensionEdge": {
        "anyOf": [
          {
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "type": "object"
          }
        ],
        "description": "An edge: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top."
      },
      "DrawingViewId": {
        "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "holes": {
        "description": "Each hole's circular rim edge: three or more for a pitch circle, one or more for the\ncentre marks the holes make.",
        "items": {
          "$ref": "#/$defs/DrawingDimensionEdge"
        },
        "type": "array"
      },
      "overshoot_mm": {
        "format": "double",
        "type": "number"
      },
      "view": {
        "$ref": "#/$defs/DrawingViewId",
        "description": "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms."
      }
    },
    "required": [
      "view",
      "holes",
      "overshoot_mm"
    ],
    "title": "AddParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.center_marks.from_holes` made from the picked holes, and the new records' ids.",
    "properties": {
      "circles": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "lines": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "made": {
        "description": "`mark` for one hole, `line` for two (a mark on each and a centre line), `circle` for more.",
        "type": "string"
      },
      "marks": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "made",
      "marks",
      "lines",
      "circles"
    ],
    "title": "MadeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
