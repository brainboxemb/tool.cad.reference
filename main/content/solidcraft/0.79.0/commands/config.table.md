{
  "referenceBackend": "solidcraft",
  "referenceCategory": "config",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "config.table",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/config.table.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/config.table.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/config.table.json)

## Input JSON Schema

Read the configuration table, optionally leaving out its cell values and rules.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` reply ` | [` RowReplyKind `](#input-json-schema-type-rowreplykind) \| ` null ` | No | \`short\` returns column keys, row ids and names, the row count and active row. Default: full. |  |


### Structure: ` reply `

- ` anyOf 1 ` — [` RowReplyKind `](#input-json-schema-type-rowreplykind)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type RowReplyKind

` "full" ` \| ` "short" `

How configuration commands reply.

- ` oneOf 1 ` — ` "full" `: The command's complete result.
- ` oneOf 2 ` — ` "short" `: A compact summary of the result.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "RowReplyKind": {
      "description": "How configuration commands reply.",
      "oneOf": [
        {
          "const": "full",
          "description": "The command's complete result.",
          "type": "string"
        },
        {
          "const": "short",
          "description": "A compact summary of the result.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read the configuration table, optionally leaving out its cell values and rules.",
  "properties": {
    "reply": {
      "anyOf": [
        {
          "$ref": "#/$defs/RowReplyKind"
        },
        {
          "type": "null"
        }
      ],
      "description": "`short` returns column keys, row ids and names, the row count and active row. Default: full."
    }
  },
  "title": "ConfigTableReadParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`config.table\` returns: the full table by default, or its row and column names.

- ` anyOf 1 ` — [` ConfigTableReply `](#output-json-schema-type-configtablereply)
- ` anyOf 2 ` — [` ConfigTableSummary `](#output-json-schema-type-configtablesummary)

### Referenced types

#### Output JSON Schema type ConfigRowSummary

` object `

A row's fixed id and name, in table order.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ConfigTableReply

` object `

What \`config.table\` and \`config.rules\` return.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` string \| null ` | Yes | The active row's name, or \`null\`. |  |
| ` columns ` | ` array ` of (` string `) | Yes | Each column's key: \`param:\<name\>\`, \`suppress:\<feature\>\`, \`suppress\_joint:\<joint\>\`, \`suppress\_occurrence:\<id\>\`, or a material or appearance column's. |  |
| ` matches ` | ` boolean ` | Yes | Whether the design still has the active row's values. |  |
| ` rows ` | ` array ` of ([` ConfigTableRow `](#output-json-schema-type-configtablerow)) | Yes | The rows, in order. |  |
| ` rules ` | ` array<any> ` | Yes | The rules, in the order they run: \`\{id, name, enabled, condition, effect\}\` each. |  |
| ` style_error ` | ` string \| null ` | Yes | Why the style columns' state couldn't be worked out. |  |
| ` style_status ` | ` array \| null ` | Yes | Each style column's state, when it could be worked out. |  |
| ` targets ` | ` array ` of ([` ConfigTarget `](#output-json-schema-type-configtarget)) | Yes | Each column: its key, a label to show, and what it drives. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type ConfigTableRow

` object `

One row of the table.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | Its fixed id: a rename keeps it. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` values ` | ` object ` | Yes | Its cell for each column, by column key. |  |
| ` failures ` | ` array ` of (` string `) | No | Features and sketches that failed: nothing built. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` sketches ` | ` array ` of (` string `) | No | Sketches that couldn't be solved and kept their last shape, or have a warning. |  |
| ` unchecked ` | ` boolean ` | No | Not built since the design or this row's cells last changed, so its problems may be out of date; \`config.rebuild\_all\`, \`config.preview\` or \`config.activate\` clears it. Left out when false, as for every row of a design opened and not changed since. |  |
| ` warnings ` | ` array ` of (` string `) | No | Features that built with a warning, such as a fillet reduced to fit. |  |


#### Output JSON Schema type ConfigTableSummary

` object `

A configuration table without cells, rules, rebuild problems or style records.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` string \| null ` | Yes | The active row's name, or null. |  |
| ` columns ` | ` array ` of (` string `) | Yes |  |  |
| ` row_count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` rows ` | ` array ` of ([` ConfigRowSummary `](#output-json-schema-type-configrowsummary)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


#### Output JSON Schema type ConfigTarget

` object `

One column of the table.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` key ` | ` string ` | Yes |  |  |
| ` label ` | ` string ` | Yes | What to show for it, such as \`Component: Bracket\`. |  |
| ` target ` | ` not specified ` | Yes | What it drives, as the design file saves it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ConfigRowSummary": {
      "description": "A row's fixed id and name, in table order.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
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
    },
    "ConfigTableReply": {
      "description": "What `config.table` and `config.rules` return.",
      "properties": {
        "active": {
          "description": "The active row's name, or `null`.",
          "type": [
            "string",
            "null"
          ]
        },
        "columns": {
          "description": "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, `suppress_occurrence:<id>`, or a\nmaterial or appearance column's.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "matches": {
          "description": "Whether the design still has the active row's values.",
          "type": "boolean"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "rows": {
          "description": "The rows, in order.",
          "items": {
            "$ref": "#/$defs/ConfigTableRow"
          },
          "type": "array"
        },
        "rules": {
          "description": "The rules, in the order they run: `{id, name, enabled, condition, effect}` each.",
          "items": true,
          "type": "array"
        },
        "style_error": {
          "description": "Why the style columns' state couldn't be worked out.",
          "type": [
            "string",
            "null"
          ]
        },
        "style_status": {
          "description": "Each style column's state, when it could be worked out.",
          "items": true,
          "type": [
            "array",
            "null"
          ]
        },
        "targets": {
          "description": "Each column: its key, a label to show, and what it drives.",
          "items": {
            "$ref": "#/$defs/ConfigTarget"
          },
          "type": "array"
        }
      },
      "required": [
        "columns",
        "targets",
        "rows",
        "rules",
        "active",
        "matches",
        "style_status",
        "style_error"
      ],
      "type": "object"
    },
    "ConfigTableRow": {
      "description": "One row of the table.",
      "properties": {
        "failures": {
          "description": "Features and sketches that failed: nothing built.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Its fixed id: a rename keeps it.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "sketches": {
          "description": "Sketches that couldn't be solved and kept their last shape, or have a warning.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "unchecked": {
          "description": "Not built since the design or this row's cells last changed, so its problems may be out\nof date; `config.rebuild_all`, `config.preview` or `config.activate` clears it. Left out\nwhen false, as for every row of a design opened and not changed since.",
          "type": "boolean"
        },
        "values": {
          "additionalProperties": {
            "type": "string"
          },
          "description": "Its cell for each column, by column key.",
          "type": "object"
        },
        "warnings": {
          "description": "Features that built with a warning, such as a fillet reduced to fit.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "id",
        "name",
        "values"
      ],
      "type": "object"
    },
    "ConfigTableSummary": {
      "description": "A configuration table without cells, rules, rebuild problems or style records.",
      "properties": {
        "active": {
          "description": "The active row's name, or null.",
          "type": [
            "string",
            "null"
          ]
        },
        "columns": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "param_warnings": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "row_count": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "rows": {
          "items": {
            "$ref": "#/$defs/ConfigRowSummary"
          },
          "type": "array"
        }
      },
      "required": [
        "columns",
        "rows",
        "row_count",
        "active"
      ],
      "type": "object"
    },
    "ConfigTarget": {
      "description": "One column of the table.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "key": {
          "type": "string"
        },
        "label": {
          "description": "What to show for it, such as `Component: Bracket`.",
          "type": "string"
        },
        "target": {
          "description": "What it drives, as the design file saves it."
        }
      },
      "required": [
        "key",
        "label",
        "target"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/ConfigTableReply"
    },
    {
      "$ref": "#/$defs/ConfigTableSummary"
    }
  ],
  "description": "What `config.table` returns: the full table by default, or its row and column names.",
  "title": "ConfigTableOutput"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
reply?: full (default, the whole table) or short (column keys, row ids and names, row_count and active row); in the full table a row not built since the design or its cells last changed has unchecked: true
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "configuration_table",
  "id": "config.table",
  "label": "Display Configuration Table",
  "panel": "CONFIGURE",
  "params": "reply?: full (default, the whole table) or short (column keys, row ids and names, row_count and active row); in the full table a row not built since the design or its cells last changed has unchecked: true",
  "ribbon": [
    {
      "group": "Configure",
      "in_menu": false,
      "label": "Config Table",
      "tab": "Model"
    },
    {
      "group": "Configurations",
      "in_menu": false,
      "label": "Config Table",
      "tab": "Manage"
    },
    {
      "group": "Configure",
      "in_menu": false,
      "label": "Config Table",
      "tab": "Sketch"
    },
    {
      "group": "Configure",
      "in_menu": false,
      "label": "Config Table",
      "tab": "Sheet Metal"
    },
    {
      "group": "Configure",
      "in_menu": false,
      "label": "Config Table",
      "tab": "Weldments"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | output: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
