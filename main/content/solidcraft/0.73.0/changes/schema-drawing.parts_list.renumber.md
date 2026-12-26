{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.parts_list.renumber — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.parts_list.renumber.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.parts_list.renumber.md)

## Input: introduced

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.61.0**

```json
null
```

**0.73.0**

```json
{
  "$defs": {
    "DrawingTableId": {
      "description": "A table's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.parts_list.renumber` takes: the list, and the renumber as `assembly.bom.renumber`\ntakes it, but in item-number order unless `order` says otherwise.",
  "properties": {
    "order": {
      "description": "`item` (the order the list shows, closing the gaps; the default) or `list` (by part number).",
      "type": "string"
    },
    "sheet": {
      "description": "The sheet, by id or name, whose only parts list is meant.",
      "type": [
        "string",
        "null"
      ]
    },
    "start": {
      "description": "The first number, 1 to 999999 (default 1).",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "step": {
      "description": "The step between numbers, 1 to 999999 (default 1).",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "table": {
      "anyOf": [
        {
          "$ref": "#/$defs/DrawingTableId"
        },
        {
          "type": "null"
        }
      ],
      "description": "The parts list. Default: `sheet`'s only one, else the drawing's only one."
    }
  },
  "title": "RenumberParams",
  "type": "object"
}
```

## Output: introduced

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.61.0**

```json
null
```

**0.73.0**

```json
{
  "$defs": {
    "BomRow": {
      "description": "One row of a bill of materials.",
      "properties": {
        "bom_type": {
          "description": "`normal`, `phantom`, `purchased` or `inseparable`.",
          "type": "string"
        },
        "children": {
          "description": "The parts placed inside it, listed under it.",
          "items": {
            "$ref": "#/$defs/BomRow"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "components": {
          "description": "At the top level: the components' ids.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "count": {
          "description": "How many are placed.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "definition": {
          "description": "The components' names, `; ` between them.",
          "type": "string"
        },
        "description": {
          "type": "string"
        },
        "duplicate": {
          "description": "Another row at its level has its number.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "each": {
          "description": "Under another row: how many are in one of that row's component.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "finish": {
          "description": "The part's finish: its finish property, else a free property named `finish`; empty when it\nhas none.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "item": {
          "description": "Its number: from 1 at the top level, and as text such as `2.1` under another row.",
          "type": [
            "integer",
            "string"
          ]
        },
        "locked": {
          "description": "A renumber keeps its number.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "mass_g": {
          "description": "With `mass`: what one of the row's parts weighs, in grams; null when unknown.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "material": {
          "description": "The physical materials of the definitions' own bodies, `; ` between them.",
          "type": "string"
        },
        "part_number": {
          "type": "string"
        },
        "properties": {
          "additionalProperties": {
            "type": "string"
          },
          "description": "At the top level: their free properties, by name.",
          "type": [
            "object",
            "null"
          ]
        },
        "provisional": {
          "description": "In a numbered view, its number isn't saved yet.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "quantity": {
          "description": "When its definitions have a `bom_quantity`: what its placements add up to; null with\n`quantity_unknown`.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "quantity_unit": {
          "description": "`pieces` or `mm`.",
          "type": [
            "string",
            "null"
          ]
        },
        "quantity_unknown": {
          "description": "`mixed` (pieces and a length) or `invalid` (a quantity that no longer evaluates).",
          "type": [
            "string",
            "null"
          ]
        },
        "revision": {
          "type": "string"
        },
        "static": {
          "description": "The values typed in for the component, shown in place of the worked-out ones.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "item",
        "part_number",
        "description",
        "revision",
        "bom_type",
        "count",
        "definition",
        "material",
        "finish"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.parts_list.renumber` returns: the list's view as `assembly.bom` lists it, renumbered.",
  "properties": {
    "component": {
      "description": "The component it lists, by id (0: the design).",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "levels": {
      "description": "`flat`, `top` or `all`.",
      "type": "string"
    },
    "numbered": {
      "description": "Whether the view's item numbers are saved.",
      "type": "boolean"
    },
    "rows": {
      "description": "The rows in item-number order; in all levels each is followed by the rows under it.",
      "items": {
        "$ref": "#/$defs/BomRow"
      },
      "type": "array"
    },
    "table": {
      "description": "The parts list renumbered.",
      "type": "string"
    },
    "total_occurrences": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "table",
    "component",
    "levels",
    "numbered",
    "rows",
    "total_occurrences"
  ],
  "title": "RenumberResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
