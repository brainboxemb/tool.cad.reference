{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.table.add",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.table.add.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.table.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.table.add.json)

## Input JSON Schema

What \`drawing.table.add\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` KindParam `](#input-json-schema-type-kindparam) | Yes |  |  |
| ` sheet ` | ` string ` | Yes | The sheet, by id or name. |  |
| ` set ` | [` TableSet `](#input-json-schema-type-tableset) | No |  |  |


### Referenced types

#### Input JSON Schema type KindParam

` string `

What a table lists: \`revision\`, or \`parts\_list\`. enum: ` ["revision", "parts_list"] `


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
| ` place ` | ` not specified ` | No | \`\{anchor: \{corner: top\_left \| top\_right \| bottom\_left \| bottom\_right, offset\_mm?: \[x, y\]\}\}\`, or \`\{at: \[x, y\]\}\`, its outline's top left from the sheet's lower-left corner. |  |
| ` row_height_mm ` | ` number ` | No |  | format: ` "double" ` |
| ` sheet ` | ` string ` | No | The sheet, by id or name. |  |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "KindParam": {
      "description": "What a table lists: `revision`, or `parts_list`.",
      "enum": [
        "revision",
        "parts_list"
      ],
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
  "description": "What `drawing.table.add` takes.",
  "properties": {
    "kind": {
      "$ref": "#/$defs/KindParam"
    },
    "set": {
      "$ref": "#/$defs/TableSet"
    },
    "sheet": {
      "description": "The sheet, by id or name.",
      "type": "string"
    }
  },
  "required": [
    "sheet",
    "kind"
  ],
  "title": "AddParams",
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
| ` warnings ` | ` array ` of (` string `) | No | Its view's item numbers couldn't be saved, so they can still move, and why. |  |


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
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sheet: id or name; kind: parts_list (at the top right; lists the component its sheet documents, else the design) or revision (at the bottom left); set?: as drawing.table.edit → {table, sheet, record: as saved, warnings?}. A parts list saves the numbers its view shows, if it has none saved, so what is printed doesn't move. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.table.add",
  "label": "Add Table",
  "panel": "",
  "params": "sheet: id or name; kind: parts_list (at the top right; lists the component its sheet documents, else the design) or revision (at the bottom left); set?: as drawing.table.edit → {table, sheet, record: as saved, warnings?}. A parts list saves the numbers its view shows, if it has none saved, so what is printed doesn't move. One undo step; no model is evaluated.",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/drawing.table.add.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.table.add.md) | unchanged | input: modified |
| [0.54.1](../../0.54.1/commands/drawing.table.add.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.table.add.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.table.add.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.table.add.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.table.add.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.table.add.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.table.add.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
