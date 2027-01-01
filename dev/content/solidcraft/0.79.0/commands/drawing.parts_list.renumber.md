{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.parts_list.renumber",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.parts_list.renumber.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.parts_list.renumber.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.parts_list.renumber.json)

## Input JSON Schema

What \`drawing.parts\_list.renumber\` takes: the list, and the renumber as \`assembly.bom.renumber\` takes it, but in item-number order unless \`order\` says otherwise.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` order ` | ` string ` | No | \`item\` (the order the list shows, closing the gaps; the default) or \`list\` (by part number). |  |
| ` sheet ` | ` string \| null ` | No | The sheet, by id or name, whose only parts list is meant. |  |
| ` start ` | ` integer ` | No | The first number, 1 to 999999 (default 1). | minimum: ` 0 `; format: ` "uint32" ` |
| ` step ` | ` integer ` | No | The step between numbers, 1 to 999999 (default 1). | minimum: ` 0 `; format: ` "uint32" ` |
| ` table ` | [` DrawingTableId `](#input-json-schema-type-drawingtableid) \| ` null ` | No | The parts list. Default: \`sheet\`'s only one, else the drawing's only one. |  |


### Structure: ` table `

- ` anyOf 1 ` — [` DrawingTableId `](#input-json-schema-type-drawingtableid)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type DrawingTableId

` string `

A table's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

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

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.parts\_list.renumber\` returns: the list's view as \`assembly.bom\` lists it, renumbered.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component it lists, by id (0: the design). | minimum: ` 0 `; format: ` "uint64" ` |
| ` levels ` | ` string ` | Yes | \`flat\`, \`top\` or \`all\`. |  |
| ` numbered ` | ` boolean ` | Yes | Whether the view's item numbers are saved. |  |
| ` rows ` | ` array ` of ([` BomRow `](#output-json-schema-type-bomrow)) | Yes | The rows in item-number order; in all levels each is followed by the rows under it. |  |
| ` table ` | ` string ` | Yes | The parts list renumbered. |  |
| ` total_occurrences ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` rows `

- ` Array item ` — [` BomRow `](#output-json-schema-type-bomrow)

### Referenced types

#### Output JSON Schema type BomRow

` object `

One row of a bill of materials.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bom_type ` | ` string ` | Yes | \`normal\`, \`phantom\`, \`purchased\` or \`inseparable\`. |  |
| ` count ` | ` integer ` | Yes | How many are placed. | minimum: ` 0 `; format: ` "uint64" ` |
| ` definition ` | ` string ` | Yes | The components' names, \`; \` between them. |  |
| ` description ` | ` string ` | Yes |  |  |
| ` finish ` | ` string ` | Yes | The part's finish: its finish property, else a free property named \`finish\`; empty when it has none. |  |
| ` item ` | ` integer \| string ` | Yes | Its number: from 1 at the top level, and as text such as \`2.1\` under another row. |  |
| ` material ` | ` string ` | Yes | The physical materials of the definitions' own bodies, \`; \` between them. |  |
| ` part_number ` | ` string ` | Yes |  |  |
| ` revision ` | ` string ` | Yes |  |  |
| ` children ` | ` array \| null ` | No | The parts placed inside it, listed under it. |  |
| ` components ` | ` array \| null ` | No | At the top level: the components' ids. |  |
| ` duplicate ` | ` boolean \| null ` | No | Another row at its level has its number. |  |
| ` each ` | ` integer \| null ` | No | Under another row: how many are in one of that row's component. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` locked ` | ` boolean \| null ` | No | A renumber keeps its number. |  |
| ` mass_g ` | ` number \| null ` | No | With \`mass\`: what one of the row's parts weighs, in grams; null when unknown. | format: ` "double" ` |
| ` properties ` | ` object \| null ` | No | At the top level: their free properties, by name. |  |
| ` provisional ` | ` boolean \| null ` | No | In a numbered view, its number isn't saved yet. |  |
| ` quantity ` | ` number \| null ` | No | When its definitions have a \`bom\_quantity\`: what its placements add up to; null with \`quantity\_unknown\`. | format: ` "double" ` |
| ` quantity_unit ` | ` string \| null ` | No | \`pieces\` or \`mm\`. |  |
| ` quantity_unknown ` | ` string \| null ` | No | \`mixed\` (pieces and a length) or \`invalid\` (a quantity that no longer evaluates). |  |
| ` static ` | ` array \| null ` | No | The values typed in for the component, shown in place of the worked-out ones. |  |


### Exact Output JSON Schema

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

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
table?: a parts list's id (default: the sheet's only parts list when `sheet` is given, else the drawing's only one; with several, give one); sheet?: id or name; start?: 1; step?: 1 (whole numbers, 1 to 999999); order?: item (default: the order the list shows, closing the gaps) | list (by part number). Numbers the rows of the list's view as assembly.bom.renumber does: each level on its own (in all levels, within its parent); locked rows keep their numbers and the others skip them; rows that are gone are forgotten. The numbers are the design's, so every parts list of that view and every balloon that reads one shows them, on every sheet. A list of a linked design is refused. One undo step of the drawing, none when nothing changes; no model is evaluated → {table, component, levels, numbered, rows: as assembly.bom gives them, total_occurrences}
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "bom",
  "id": "drawing.parts_list.renumber",
  "label": "Renumber",
  "panel": "",
  "params": "table?: a parts list's id (default: the sheet's only parts list when `sheet` is given, else the drawing's only one; with several, give one); sheet?: id or name; start?: 1; step?: 1 (whole numbers, 1 to 999999); order?: item (default: the order the list shows, closing the gaps) | list (by part number). Numbers the rows of the list's view as assembly.bom.renumber does: each level on its own (in all levels, within its parent); locked rows keep their numbers and the others skip them; rows that are gone are forgotten. The numbers are the design's, so every parts list of that view and every balloon that reads one shows them, on every sheet. A list of a linked design is refused. One undo step of the drawing, none when nothing changes; no model is evaluated → {table, component, levels, numbered, rows: as assembly.bom gives them, total_occurrences}",
  "ribbon": [
    {
      "group": "Assembly",
      "in_menu": true,
      "label": "Renumber",
      "tab": "Parts & Tables"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: introduced, output: introduced |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | unchanged |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
