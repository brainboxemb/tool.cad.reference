{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.revision_table",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.revision_table.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.revision_table.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.revision_table.json)

## Input JSON Schema

What \`drawing.revision\_table\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sheet ` | ` string ` | Yes | The sheet, by id or name. |  |
| ` first ` | [` RowSet `](#input-json-schema-type-rowset) \| ` null ` | No | The texts of a first revision, added with the table when the drawing has no revision yet (its revision the drawing's first number unless given). |  |


### Structure: ` first `

- ` anyOf 1 ` — [` RowSet `](#input-json-schema-type-rowset)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type RowSet

` object `

A row's texts as typed, and whether the table hides it: each left out stays as it is.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` checker ` | ` string ` | No |  |  |
| ` date ` | ` string ` | No |  |  |
| ` description ` | ` string ` | No |  |  |
| ` designer ` | ` string ` | No |  |  |
| ` hidden ` | ` boolean ` | No | Hidden from the revision table; still the newest revision while it is the last row. |  |
| ` revision ` | ` string ` | No | One line: a number, or letters when the drawing letters its revisions. |  |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "RowSet": {
      "additionalProperties": false,
      "description": "A row's texts as typed, and whether the table hides it: each left out stays as it is.",
      "properties": {
        "checker": {
          "type": "string"
        },
        "date": {
          "type": "string"
        },
        "description": {
          "type": "string"
        },
        "designer": {
          "type": "string"
        },
        "hidden": {
          "description": "Hidden from the revision table; still the newest revision while it is the last row.",
          "type": "boolean"
        },
        "revision": {
          "description": "One line: a number, or letters when the drawing letters its revisions.",
          "type": "string"
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.revision_table` takes.",
  "properties": {
    "first": {
      "anyOf": [
        {
          "$ref": "#/$defs/RowSet"
        },
        {
          "type": "null"
        }
      ],
      "description": "The texts of a first revision, added with the table when the drawing has no revision yet\n(its revision the drawing's first number unless given)."
    },
    "sheet": {
      "description": "The sheet, by id or name.",
      "type": "string"
    }
  },
  "required": [
    "sheet"
  ],
  "title": "RevisionTableParams",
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
sheet: id or name; first?: {revision?, description?, designer?, checker?, date?, hidden?}: when the drawing has no revision yet, its first row, added with the table (the revision, when not given, the drawing's first number) → as drawing.table.add with kind revision: the drawing's revision rows, at the sheet's bottom left. The ribbon's button gives the first row First Issue, today's date and Drawn the name last given. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "drawing_revision_table",
  "id": "drawing.revision_table",
  "label": "Revision Table",
  "panel": "TABLES",
  "params": "sheet: id or name; first?: {revision?, description?, designer?, checker?, date?, hidden?}: when the drawing has no revision yet, its first row, added with the table (the revision, when not given, the drawing's first number) → as drawing.table.add with kind revision: the drawing's revision rows, at the sheet's bottom left. The ribbon's button gives the first row First Issue, today's date and Drawn the name last given. One undo step; no model is evaluated.",
  "ribbon": [
    {
      "group": "Tables",
      "in_menu": false,
      "label": "Revision Tbl.",
      "tab": "Parts & Tables"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "DRAWING PARTS"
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
