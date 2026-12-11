{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sheet",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sheet.export_bend_table",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sheet.export_bend_table.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sheet.export_bend_table.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sheet.export_bend_table.json)

## Input JSON Schema

Export a sheet's bend table: a row per bend, in mm and degrees, with the rule and the bend's centre line in flat coordinates. A bend that cut-outs split has a row for each piece.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | No | The sheet metal body. Default: the last sheet. | default: ` null ` |
| ` format ` | [` BendTableFormat `](#input-json-schema-type-bendtableformat) \| ` null ` | No | csv (a header and a row per bend, quoted body and rule names, CRLF line ends) or json (the flat pattern that \`sheet.flat\_pattern\` returns, as text). Default: csv. |  |
| ` path ` | ` string \| null ` | No | The file to write. Default (or blank): no file; the reply holds the table's text. | default: ` null ` |


### Structure: ` format `

- ` anyOf 1 ` — [` BendTableFormat `](#input-json-schema-type-bendtableformat)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type BendTableFormat

` string `

csv or json, in any case. pattern: ` "^([Cc][Ss][Vv]\|[Jj][Ss][Oo][Nn])$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "BendTableFormat": {
      "description": "csv or json, in any case.",
      "pattern": "^([Cc][Ss][Vv]|[Jj][Ss][Oo][Nn])$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Export a sheet's bend table: a row per bend, in mm and degrees, with the rule and the bend's\ncentre line in flat coordinates. A bend that cut-outs split has a row for each piece.",
  "properties": {
    "body": {
      "default": null,
      "description": "The sheet metal body. Default: the last sheet.",
      "type": [
        "string",
        "null"
      ]
    },
    "format": {
      "anyOf": [
        {
          "$ref": "#/$defs/BendTableFormat"
        },
        {
          "type": "null"
        }
      ],
      "description": "csv (a header and a row per bend, quoted body and rule names, CRLF line ends) or json (the\nflat pattern that `sheet.flat_pattern` returns, as text). Default: csv."
    },
    "path": {
      "default": null,
      "description": "The file to write. Default (or blank): no file; the reply holds the table's text.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "BendTableParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sheet.export\_bend\_table\` returns: the file it wrote, or the table's text.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

This schema is composed with ` anyOf `. Each object variant is shown separately; the exact JSON Schema below remains authoritative.

### anyOf variant 1

The table went to \`path\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bends ` | ` integer ` | Yes | How many rows the table has: one per bend, or per stretch of a bend that cut-outs split. | minimum: ` 0 `; format: ` "uint" ` |
| ` format ` | [` BendTableFormat `](#output-json-schema-type-bendtableformat) | Yes |  |  |
| ` path ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### anyOf variant 2

No \`path\`: the table's text.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bends ` | ` integer ` | Yes | How many rows the table has: one per bend, or per stretch of a bend that cut-outs split. | minimum: ` 0 `; format: ` "uint" ` |
| ` format ` | [` BendTableFormat `](#output-json-schema-type-bendtableformat) | Yes |  |  |
| ` text ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |



### Referenced types

#### Output JSON Schema type BendTableFormat

` string `

The form of a bend table. enum: ` ["csv", "json"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BendTableFormat": {
      "description": "The form of a bend table.",
      "enum": [
        "csv",
        "json"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "The table went to `path`.",
      "properties": {
        "bends": {
          "description": "How many rows the table has: one per bend, or per stretch of a bend that cut-outs split.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "format": {
          "$ref": "#/$defs/BendTableFormat"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "path": {
          "type": "string"
        }
      },
      "required": [
        "path",
        "format",
        "bends"
      ],
      "type": "object"
    },
    {
      "description": "No `path`: the table's text.",
      "properties": {
        "bends": {
          "description": "How many rows the table has: one per bend, or per stretch of a bend that cut-outs split.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "format": {
          "$ref": "#/$defs/BendTableFormat"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "text": {
          "type": "string"
        }
      },
      "required": [
        "format",
        "text",
        "bends"
      ],
      "type": "object"
    }
  ],
  "description": "What `sheet.export_bend_table` returns: the file it wrote, or the table's text.",
  "title": "BendTableResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?, format?: csv|json (default csv), path? → bend table in mm and degrees, including rule and flat centre-line coordinates; angle_deg is the bend angle and included_angle_deg the angle left between the bend's sides (180° less it); a bend that cut-outs split has a row for each piece
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bendtable",
  "id": "sheet.export_bend_table",
  "label": "Export Bend Table",
  "panel": "",
  "params": "body?, format?: csv|json (default csv), path? → bend table in mm and degrees, including rule and flat centre-line coordinates; angle_deg is the bend angle and included_angle_deg the angle left between the bend's sides (180° less it); a bend that cut-outs split has a row for each piece",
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
| [0.57.0](../../0.57.0/commands/sheet.export_bend_table.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sheet.export_bend_table.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sheet.export_bend_table.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sheet.export_bend_table.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sheet.export_bend_table.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sheet.export_bend_table.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sheet.export_bend_table.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sheet.export_bend_table.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sheet.export_bend_table.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sheet.export_bend_table.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sheet.export_bend_table.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
