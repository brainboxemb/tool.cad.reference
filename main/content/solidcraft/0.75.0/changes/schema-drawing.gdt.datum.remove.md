{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.gdt.datum.remove — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.gdt.datum.remove.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.gdt.datum.remove.md)

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/layout ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/GdtLayoutResult"}, {"type": "null"}], "description": "After an edit, where the frame or datum feature sits on its sheet, as inspecting it answers."} ` |
| ` /properties/layout_why ` | **Not present** | ` {"description": "Why it has no layout, or no triangle on the dimension it is on.", "type": ["string", "null"]} ` |

#### Value pair 1: ` /$defs `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "ArrowResult": {
    "description": "An arrowhead of a dimension on its sheet.",
    "properties": {
      "end": {
        "anyOf": [
          {
            "$ref": "#/$defs/LineEnd"
          },
          {
            "type": "null"
          }
        ],
        "description": "The end of its dimension line it is at, whose style is the dimension's `first_end` or\n`second_end`; none for a note's."
      },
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
  },
  "GdtLayoutResult": {
    "description": "Where a frame's or datum feature's parts sit on its sheet, in paper millimetres from the sheet's\nlower-left corner (the frame of `drawing.scene`), as the sheet draws them.",
    "properties": {
      "arrows": {
        "description": "The leader's arrowhead, for a frame.",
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
        "description": "Its leader, when it has one: from what it marks to its box, before the arrowhead or the\ntriangle takes its part of the line.",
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
        "description": "Its box along the middle of its lines, its corners in the order of a note's: start and end along its foot, then\nend and start along its top.",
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
        "type": "array"
      },
      "triangle": {
        "description": "A datum feature's filled triangle, when it has one: one end of its base on what it marks, its\napex, the other end.",
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": [
          "array",
          "null"
        ]
      }
    },
    "required": [
      "text_box",
      "leaders",
      "arrows"
    ],
    "type": "object"
  },
  "LineEnd": {
    "description": "Which end of a dimension line an arrow is at, by what the dimension measures and not by where it\nis drawn: the first is at the first thing it names (a baseline set's origin, the link's earlier\npoint in a chain), and on a radius or a diameter at the rim nearest its text.",
    "enum": [
      "first",
      "second"
    ],
    "type": "string"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
