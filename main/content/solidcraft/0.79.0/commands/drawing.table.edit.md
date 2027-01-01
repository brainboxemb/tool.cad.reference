{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.table.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.table.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.table.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.table.edit.json)

## Input JSON Schema

What \`drawing.table.edit\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` set ` | [` TableSet `](#input-json-schema-type-tableset) | Yes |  |  |
| ` table ` | [` DrawingTableId `](#input-json-schema-type-drawingtableid) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingTableId

` string `

A table's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type ListSet

` object `

The view a parts list lists, as \`assembly.bom\` takes it: each left out stays as it is, or is the default on a new list.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` not specified ` | No | Id or name. A new list takes the component its sheet documents, else the design. |  |
| ` group_by ` | ` string ` | No | \`part\_number\` or \`definition\`. |  |
| ` group_children ` | ` boolean ` | No |  |  |
| ` levels ` | ` string ` | No | \`flat\`, \`top\` or \`all\`. |  |
| ` mass ` | ` not specified ` | No | How it shows a mass: \`\{unit: g \| kg \| lb, decimals: 0 to 6\}\` (default kg to 2). |  |
| ` press_in_hardware ` | ` boolean ` | No | A row for each kind of press-in hardware in the parts listed, with how many (default true on a new list; a list saved without it has none). |  |
| ` show_purchased_contents ` | ` boolean ` | No |  |  |


#### Input JSON Schema type TableSet

` object `

What a table reads like and where it sits: each left out stays as it is.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cap_mm ` | ` number ` | No |  | format: ` "double" ` |
| ` columns ` | ` any ` | No |  |  |
| ` filter ` | ` any ` | No |  |  |
| ` heading ` | ` string ` | No | \`top\` or \`bottom\`. |  |
| ` list ` | [` ListSet `](#input-json-schema-type-listset) | No | A parts list's view: refused on a revision table. |  |
| ` overrides ` | ` any ` | No |  |  |
| ` padding_horizontal_mm ` | ` number ` | No | From a cell's text to the lines at its left and right: 0 to 100, 1 when the record gives none. | format: ` "double" ` |
| ` padding_vertical_mm ` | ` number ` | No | From a cell's text to the lines above and below it: 0 to 100, 1 when the record gives none. A row its height leaves less for grows. | format: ` "double" ` |
| ` place ` | ` not specified ` | No | \`\{anchor: \{corner: top\_left \| top\_right \| bottom\_left \| bottom\_right, offset\_mm?: \[x, y\]\}\}\`, or \`\{at: \[x, y\]\}\`, its outline's top left from the sheet's lower-left corner. |  |
| ` row_height_mm ` | ` number ` | No |  | format: ` "double" ` |
| ` sheet ` | ` string ` | No | The sheet, by id or name. |  |


### Exact Input JSON Schema

```json
{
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
        "press_in_hardware": {
          "description": "A row for each kind of press-in hardware in the parts listed, with how many (default true on a new list; a list saved\nwithout it has none).",
          "type": "boolean"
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
        "padding_horizontal_mm": {
          "description": "From a cell's text to the lines at its left and right: 0 to 100, 1 when the record gives none.",
          "format": "double",
          "type": "number"
        },
        "padding_vertical_mm": {
          "description": "From a cell's text to the lines above and below it: 0 to 100, 1 when the record gives none. A row\nits height leaves less for grows.",
          "format": "double",
          "type": "number"
        },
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
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A table on a sheet.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` record ` | ` not specified ` | Yes | The record, as the drawing saves it. |  |
| ` sheet ` | ` string ` | Yes |  |  |
| ` table ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` warnings ` | ` array ` of (` string `) | No | Its view's item numbers couldn't be saved, so they can still move, and why; an override just given that names no row. |  |


### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A table on a sheet.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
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
      "description": "Its view's item numbers couldn't be saved, so they can still move, and why; an override just\ngiven that names no row.",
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
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
table: its id; set: {sheet?, list?: {component?, levels?, group_by?, group_children?, show_purchased_contents?, press_in_hardware?: a row for each kind of press-in hardware, true on a new list, mass?: {unit: g|kg|lb, decimals}}, columns?, heading?: top|bottom, row_height_mm?, padding_horizontal_mm? and padding_vertical_mm?: from a cell's text to its lines, 1 on a new table, cap_mm?, filter?, overrides?, place?: {anchor: {corner, offset_mm?}} or {at: [x, y]}}, columns, filter ({only?, ballooned?: sheet|drawing: only the rows a balloon there reads, text?}) and overrides ([{row, column, text}]: row, a row's key or its part number, saved as the key) as a drawing saves them → as drawing.table.add, warnings naming any override that names no row. One undo step, none when nothing changes.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.table.edit",
  "label": "Edit Table",
  "panel": "",
  "params": "table: its id; set: {sheet?, list?: {component?, levels?, group_by?, group_children?, show_purchased_contents?, press_in_hardware?: a row for each kind of press-in hardware, true on a new list, mass?: {unit: g|kg|lb, decimals}}, columns?, heading?: top|bottom, row_height_mm?, padding_horizontal_mm? and padding_vertical_mm?: from a cell's text to its lines, 1 on a new table, cap_mm?, filter?, overrides?, place?: {anchor: {corner, offset_mm?}} or {at: [x, y]}}, columns, filter ({only?, ballooned?: sheet|drawing: only the rows a balloon there reads, text?}) and overrides ([{row, column, text}]: row, a row's key or its part number, saved as the key) as a drawing saves them → as drawing.table.add, warnings naming any override that names no row. One undo step, none when nothing changes.",
  "ribbon": [],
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
