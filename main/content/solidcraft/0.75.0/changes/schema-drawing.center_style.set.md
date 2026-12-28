{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.center_style.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.center_style.set.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.center_style.set.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "The drawing's centre style: each length on paper, in millimetres, and where centre marks and lines\nbreak. One left out keeps its value.",
    "properties": {
      "break_at_text": {
        "default": null,
        "description": "Whether every other annotation that carries text breaks a centre mark or line too, as a\ndimension's text does: notes, balloons, GD&T, view labels, detail and section letters, symbols'\ntext and revision tags.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "break_mm": {
        "default": null,
        "description": "The break each side of a dimension's line or text that a centre mark or line crosses.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "breaks": {
        "description": "What of a dimension breaks a centre mark or line: `text_and_lines` (the default) or `text`.",
        "enum": [
          "text_and_lines",
          "text"
        ],
        "type": "string"
      },
      "extension_mm": {
        "default": null,
        "description": "How far automatic centre marks and lines run past their circle or ends, and where the Center\nMark and Center Line tools start.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "gap_mm": {
        "default": null,
        "description": "The gap between a centre mark's small cross and its arms; 0 for one stroke each way.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "mark_mm": {
        "default": null,
        "description": "The small cross's size, end to end, drawn once a mark has a gap.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "pitch_text": {
        "description": "The text a new pitch circle dimension starts with, `{value}` standing for its measured\ndiameter or radius; `null` for the default, `{value} PCD`. Placed dimensions keep their own.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "StyleParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "changed": {
        "description": "The lengths, breaks, and `pitch_text`, this call changed.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "own": {
        "description": "Whether the drawing keeps a style of its own; false: the default, saved as nothing.",
        "type": "boolean"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "style": {
        "description": "The style the drawing's centre marks and lines are drawn in now, each length in millimetres,\n`breaks` and `break_at_text`, and `pitch_text`, the text a new pitch circle dimension starts\nwith."
      }
    },
    "required": [
      "style",
      "own",
      "changed"
    ],
    "title": "StyleResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
