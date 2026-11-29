{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.table.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.table.edit.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.table.edit.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingTableId": {
        "description": "A table's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      },
      "ListSet": {
        "additionalProperties": false,
        "description": "The view a parts list lists, as `assembly.bom` takes it: each left out stays as it is, or is the\ndefault on a new list.",
        "properties": {
          "component": {
            "description": "Id or name. A new list takes the component its sheet documents, else the design."
          },
          "group_by": {
            "description": "`part_number` or `definition`.",
            "type": "string"
          },
          "group_children": {
            "type": "boolean"
          },
          "levels": {
            "description": "`flat`, `top` or `all`.",
            "type": "string"
          },
          "mass": {
            "description": "How it shows a mass: `{unit: g | kg | lb, decimals: 0 to 6}` (default kg to 2)."
          },
          "show_purchased_contents": {
            "type": "boolean"
          }
        },
        "type": "object"
      },
      "TableSet": {
        "additionalProperties": false,
        "description": "What a table reads like and where it sits: each left out stays as it is.",
        "properties": {
          "cap_mm": {
            "format": "double",
            "type": "number"
          },
          "columns": true,
          "filter": true,
          "heading": {
            "description": "`top` or `bottom`.",
            "type": "string"
          },
          "list": {
            "$ref": "#/$defs/ListSet",
            "description": "A parts list's view: refused on a revision table."
          },
          "overrides": true,
          "place": {
            "description": "`{anchor: {corner: top_left | top_right | bottom_left | bottom_right, offset_mm?: [x, y]}}`,\nor `{at: [x, y]}`, its outline's top left from the sheet's lower-left corner."
          },
          "row_height_mm": {
            "format": "double",
            "type": "number"
          },
          "sheet": {
            "description": "The sheet, by id or name.",
            "type": "string"
          }
        },
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.table.edit` takes.",
    "properties": {
      "set": {
        "$ref": "#/$defs/TableSet"
      },
      "table": {
        "$ref": "#/$defs/DrawingTableId"
      }
    },
    "required": [
      "table",
      "set"
    ],
    "title": "EditParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "A table on a sheet.",
    "properties": {
      "record": {
        "description": "The record, as the drawing saves it."
      },
      "sheet": {
        "type": "string"
      },
      "table": {
        "type": "string"
      },
      "warnings": {
        "description": "Its view's item numbers couldn't be saved, so they can still move, and why.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "table",
      "sheet",
      "record"
    ],
    "title": "TableResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
