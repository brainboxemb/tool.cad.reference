{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.note.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.note.inspect.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/drawing.note.inspect.md)

[Current command](../commands/drawing.note.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/ArrowResult ` | See value pair 1 | See value pair 1 |
| ` /$defs/FieldResult/description ` | ` "One field a note reads." ` | ` "One field a note, or a placed symbol's text, reads." ` |
| ` /$defs/FieldResult/properties/source/description ` | `` "`component`, `drawing`, `sheet` or `revision`." `` | `` "`component`, `drawing`, `sheet`, `revision`, or `prompt` for a placed symbol's." `` |
| ` /$defs/NoteLayoutResult ` | See value pair 4 | See value pair 4 |
| ` /properties/layout ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/NoteLayoutResult"}, {"type": "null"}], "description": "Where it sits on its sheet now, the model read as it is now; none when it isn't drawn."} ` |
| ` /properties/layout_why ` | **Not present** | `` {"description": "Why it has no layout, or no box for its text or a leader, when `status` doesn't already say it.", "type": ["string", "null"]} `` |

#### Value pair 1: ` /$defs/ArrowResult `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "An arrowhead of a dimension on its sheet.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "points": {
      "description": "The unit direction it points in.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "tip": {
      "description": "Its tip: paper millimetres from the sheet's lower-left corner.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "tip",
    "points"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/NoteLayoutResult `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "Where a note's parts sit on its sheet, in paper millimetres from the sheet's lower-left corner (the\nframe of `drawing.scene`), as the sheet draws them.",
  "properties": {
    "arrows": {
      "description": "Each leader's arrowhead, in the same order.",
      "items": {
        "$ref": "#/$defs/ArrowResult"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "leaders": {
      "description": "Each leader found, in order (its anchor's first, then its branches'): from its arrow's tip\nthrough its elbow to its end by the text, its landing included, before the arrowhead stops its\nline at its base.",
      "items": {
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "type": "array"
      },
      "type": "array"
    },
    "text_box": {
      "description": "Its set text's box (its lines' height and measured width): start and end along its foot, then\nend and start along its top. None when its text can't be set.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "maxItems": 4,
      "minItems": 4,
      "type": [
        "array",
        "null"
      ]
    }
  },
  "required": [
    "leaders",
    "arrows"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
