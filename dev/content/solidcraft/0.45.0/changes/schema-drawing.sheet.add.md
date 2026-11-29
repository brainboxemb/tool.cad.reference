{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.sheet.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.sheet.add.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.sheet.add.md)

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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Add a sheet after another: it takes that sheet's paper, border, title block and resolution,\nunless told otherwise, and a name of its own; it documents nothing and leaves nothing out unless\ntold.\nOne undo step.",
    "properties": {
      "after": {
        "description": "The sheet it follows, by id or name. Default: the last.",
        "type": "string"
      },
      "documents": {
        "description": "The component it documents, `{\"source\": id, \"component\": id}` (component 0, the\ndefault, is the design itself), or `null` for none."
      },
      "dpi": {
        "description": "The resolution its pictures are rendered at: 25 to 2400 dots per inch.",
        "format": "double",
        "type": "number"
      },
      "excluded": {
        "additionalProperties": true,
        "description": "What it leaves out, `{\"count\"?: true|false, \"print\"?: true|false}`: from the bill of\nmaterials' counts, from printing. A flag not given is kept.",
        "type": "object"
      },
      "line_group": {
        "anyOf": [
          {
            "$ref": "#/$defs/LineGroup"
          },
          {
            "type": "null"
          }
        ],
        "description": "The ISO 128 line group its views are drawn in, by its wide line: `\"0.25\"`, `\"0.35\"`,\n`\"0.5\"`, `\"0.7\"`, `\"1\"`, `\"1.4\"` or `\"2\"`; `null` for the drawing's. A view may choose another."
      },
      "name": {
        "description": "Its name: 1 to 256 bytes, not only spaces. Names may repeat (a sheet is then named by id).",
        "type": "string"
      },
      "orientation": {
        "description": "`landscape` or `portrait`.",
        "type": "string"
      },
      "size": {
        "description": "Its paper: `{\"standard\": \"a3\"}` (ISO A0 to A4, B and C sizes, US letter and the like) or\n`{\"custom\": {\"sides_mm\": [w, h]}}`, each side above 0 and at most 5000 mm. Its border\nmust lay out on it."
      },
      "title_block": {
        "description": "Its title block: a definition (`size_mm`, `outline_line_mm`, `cell_line_mm`, `cells`) that\nsits on the drawing border's lower-right corner and must fit inside it, `\"built-in\"` for the\nbuilt-in block, or `null` for none."
      },
      "title_block_overrides": {
        "description": "Text shown in place of its title block cells' values, by cell name (each a text cell of\nits block): `{cell: text}`, merged into the ones it has; `null` for a cell drops its\noverride, `null` for all of them drops them all. The values are still worked out, and\n`drawing.inspect` shows them beside."
      }
    },
    "title": "SheetAddParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "BoxResult": {
        "description": "A box on the sheet, in paper millimetres.",
        "properties": {
          "max": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "min": {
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
          "min",
          "max"
        ],
        "type": "object"
      },
      "OutsideResult": {
        "description": "A view whose boundary leaves its sheet's drawing space, and where it sits.",
        "properties": {
          "boundary_mm": {
            "$ref": "#/$defs/BoxResult"
          },
          "unmeasured": {
            "description": "With nothing to measure, why its boundary is the placeholder's, as `extents.provenance`\nnames it in `drawing.view.inspect`.",
            "type": [
              "string",
              "null"
            ]
          },
          "view": {
            "type": "string"
          }
        },
        "required": [
          "view",
          "boundary_mm"
        ],
        "type": "object"
      },
      "SheetName": {
        "description": "One of the drawing's sheets.",
        "properties": {
          "id": {
            "type": "string"
          },
          "name": {
            "type": "string"
          }
        },
        "required": [
          "id",
          "name"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What the sheet commands return: the drawing's sheets in order, the new sheet's id from\n`drawing.sheet.add`, and the views a change of paper leaves outside from `drawing.sheet.set`.",
    "properties": {
      "lost": {
        "description": "After a new title block from `drawing.sheet.set`, the cells whose typed text it drops: it has\nno text cell of that name.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "outside": {
        "description": "After a change of paper or title block, the sheet's views whose boundary leaves its drawing\nspace or lies over its title block. None is moved: what goes where stays the drawing's\nauthor's choice.",
        "items": {
          "$ref": "#/$defs/OutsideResult"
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
      "sheet": {
        "type": [
          "string",
          "null"
        ]
      },
      "sheets": {
        "items": {
          "$ref": "#/$defs/SheetName"
        },
        "type": "array"
      }
    },
    "required": [
      "sheets"
    ],
    "title": "SheetsResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
