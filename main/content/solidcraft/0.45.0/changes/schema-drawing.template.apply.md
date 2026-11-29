{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.template.apply — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.template.apply.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.template.apply.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Give each sheet of the drawing open the paper, drawing border and title block of a template's\nsheet, moving nothing.",
    "properties": {
      "dry_run": {
        "description": "True to answer what would change without changing anything. Default: false.",
        "type": "boolean"
      },
      "template": {
        "description": "A built-in's name, as `drawing.template.list` lists it, or a .json template file\n(`drawing.template.save`). Its sheet in each sheet's place is applied, its last for the\nsheets past its own.",
        "type": "string"
      }
    },
    "required": [
      "template"
    ],
    "title": "TemplateApplyParams",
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
      "SheetTemplateChange": {
        "description": "A sheet a template changes, and what of it.",
        "properties": {
          "border": {
            "description": "It takes the template sheet's drawing border.",
            "type": "boolean"
          },
          "lost": {
            "description": "The cells whose typed text is dropped: the new block has no text cell of their name.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "paper": {
            "description": "It takes the template sheet's paper.",
            "type": "boolean"
          },
          "sheet": {
            "type": "string"
          },
          "title_block": {
            "description": "It takes the template sheet's title block.",
            "type": "boolean"
          }
        },
        "required": [
          "sheet",
          "paper",
          "border",
          "title_block",
          "lost"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.template.apply` returns.",
    "properties": {
      "changed": {
        "description": "Each sheet that changes, in order.",
        "items": {
          "$ref": "#/$defs/SheetTemplateChange"
        },
        "type": "array"
      },
      "dry_run": {
        "description": "Whether the call only answered, changing nothing.",
        "type": "boolean"
      },
      "outside": {
        "description": "The views on a restyled sheet that fall outside its drawing space or over its title block.\nNone is moved.",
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
      }
    },
    "required": [
      "changed",
      "outside",
      "dry_run"
    ],
    "title": "TemplateApplyResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
