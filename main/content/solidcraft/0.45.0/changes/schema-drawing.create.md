{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.create.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.create.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "LineGroup": {
        "description": "An ISO 128 line group, by its wide line in millimetres.",
        "enum": [
          "0.25",
          "0.35",
          "0.5",
          "0.7",
          "1",
          "1.4",
          "2"
        ],
        "type": "string"
      },
      "SnapshotSheet": {
        "additionalProperties": false,
        "description": "The page the view fits and centres on (A3 landscape at 300 dpi when not given).",
        "properties": {
          "dpi": {
            "maximum": 2400.0,
            "minimum": 25.0,
            "type": "number"
          },
          "orientation": {
            "enum": [
              "landscape",
              "portrait"
            ],
            "type": "string"
          },
          "size": {
            "anyOf": [
              {
                "additionalProperties": false,
                "properties": {
                  "standard": {
                    "enum": [
                      "a0",
                      "a1",
                      "a2",
                      "a3",
                      "a4",
                      "a5",
                      "letter",
                      "legal",
                      "ansi_a",
                      "ansi_b",
                      "ansi_c",
                      "ansi_d",
                      "ansi_e",
                      "ansi_f",
                      "arch_a",
                      "arch_b",
                      "arch_c",
                      "arch_d",
                      "arch_e",
                      "arch_e1"
                    ],
                    "type": "string"
                  }
                },
                "required": [
                  "standard"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "custom": {
                    "additionalProperties": false,
                    "properties": {
                      "sides_mm": {
                        "items": {
                          "exclusiveMinimum": 0,
                          "type": "number"
                        },
                        "maxItems": 2,
                        "minItems": 2,
                        "type": "array"
                      }
                    },
                    "required": [
                      "sides_mm"
                    ],
                    "type": "object"
                  }
                },
                "required": [
                  "custom"
                ],
                "type": "object"
              }
            ]
          }
        },
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Make a drawing of the design from a template, with ids of its own, and open it.",
    "properties": {
      "first_sheet_name": {
        "description": "The first sheet's name, overriding the template's name when supplied.",
        "type": "string"
      },
      "first_sheet_paper": {
        "$ref": "#/$defs/SnapshotSheet",
        "description": "The first sheet's paper size, orientation and DPI when supplied."
      },
      "font": {
        "description": "The font family its text is set in, by name, never a file (\"\": the built-in font).",
        "type": "string"
      },
      "language": {
        "description": "Its content language, a BCP 47 tag (the template's when not given).",
        "type": "string"
      },
      "line_group": {
        "$ref": "#/$defs/LineGroup",
        "description": "The ISO 128 line group its lines are drawn in (the template's when not given)."
      },
      "name": {
        "description": "The drawing's name (the design's when not given).",
        "type": "string"
      },
      "omit_first_sheet_title_block": {
        "default": false,
        "description": "Starts the first sheet without a title block when true.",
        "type": "boolean"
      },
      "projection": {
        "description": "First or third angle projection.",
        "enum": [
          "first",
          "third"
        ],
        "type": "string"
      },
      "source": {
        "description": "Another design file to draw instead of this design, which may then be empty: a design\nfile's path, at most 4096 bytes.",
        "type": "string"
      },
      "standard_views": {
        "default": false,
        "description": "Place front, top, right and isometric views on the first sheet at a fitted scale.",
        "type": "boolean"
      },
      "template": {
        "description": "A built-in's name (`drawing.template.list`) or a .json template file\n(`drawing.template.save`): the design's kind's built-in when not given.",
        "type": "string"
      },
      "units": {
        "description": "\"follow_model\" (the model's unit), or one length unit such as \"mm\".",
        "type": "string"
      }
    },
    "title": "DrawingCreateParams",
    "type": "object"
  },
  "output": null
}
```

Native metadata comparison only; runtime compatibility is not verified.
