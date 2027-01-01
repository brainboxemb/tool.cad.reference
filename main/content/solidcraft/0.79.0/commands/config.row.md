{
  "referenceBackend": "solidcraft",
  "referenceCategory": "config",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "config.row",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/config.row.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/config.row.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/config.row.json)

## Input JSON Schema

Add a row to the configuration table, change one, rename it or delete it. A new row starts from \`from\`'s cells, or the design's current values; \`values\` then sets cells. Rows are checked against the table's rules, and a parameter value against the parameters it drives, before anything changes. The design keeps its active row's values until a row is activated. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` \| ` integer ` | Yes | The row, by name (1 to 128 bytes once spaces at either end are dropped) or by id. A name the table doesn't have adds a row (at most 2000); an id must be one of its rows. |  |
| ` delete ` | ` boolean \| null ` | No | Delete the row instead; \`from\`, \`values\` and \`rename\` are then not used. The last row can't be deleted while the table has rules. Default: false. | default: ` null ` |
| ` from ` | [` RowRef `](#input-json-schema-type-rowref) \| ` null ` | No | A row to copy the cells of, by name or id. Default: the row's own cells, or the design's current values for a new row. |  |
| ` index ` | ` integer ` | No | Move the row, which must exist, to this place in the table (0 is the first row); the other rows keep their order. \`from\`, \`values\` and \`rename\` are then not used. Default: the row stays where it is. | minimum: ` 0 `; format: ` "uint64" ` |
| ` rename ` | ` string ` | No | A new name for the row, which must exist: 1 to 128 bytes once spaces at either end are dropped, not another row's. | minLength: ` 1 `; maxLength: ` 128 ` |
| ` reply ` | [` RowReplyKind `](#input-json-schema-type-rowreplykind) \| ` null ` | No | What the edit replies with: \`full\`, the whole table as \`config.table\` gives it, or \`short\`, an acknowledgment of the one row whose size doesn't grow with the table (for a script that adds many rows). Default: full. |  |
| ` values ` | ` object ` | No | Cells to set, by column key as \`config.table\` lists it (\`param:W\`, \`suppress:Block\`, \`suppress\_joint:Angle1\`, \`suppress\_occurrence:42\`, \`material:Body1\`…), or by a parameter's, suppressed feature's, or suppressed joint's name. A cell is an expression for a parameter, true or false (suppressed) for a feature, occurrence or joint, a material's name for a material column, and a look's name or a look object for a look column; at most 4096 bytes. Each key must be a column the table has. |  |


### Structure: ` from `

- ` anyOf 1 ` — [` RowRef `](#input-json-schema-type-rowref)
- ` anyOf 2 ` — ` null `

### Structure: ` name `

- ` anyOf 1 ` — ` string `: minLength: ` 1 `; maxLength: ` 128 `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `

### Structure: ` reply `

- ` anyOf 1 ` — [` RowReplyKind `](#input-json-schema-type-rowreplykind)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type RowRef

` string ` \| ` integer `

A configuration row: its name, or its id as \`config.table\` lists it.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type RowReplyKind

` "full" ` \| ` "short" `

How configuration commands reply.

- ` oneOf 1 ` — ` "full" `: The command's complete result.
- ` oneOf 2 ` — ` "short" `: A compact summary of the result.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "RowRef": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "A configuration row: its name, or its id as `config.table` lists it."
    },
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
  "description": "Add a row to the configuration table, change one, rename it or delete it. A new row starts\nfrom `from`'s cells, or the design's current values; `values` then sets cells. Rows are checked\nagainst the table's rules, and a parameter value against the parameters it drives, before\nanything changes. The design keeps its active row's values until a row is activated. One undo\nstep.",
  "properties": {
    "delete": {
      "default": null,
      "description": "Delete the row instead; `from`, `values` and `rename` are then not used. The last row can't\nbe deleted while the table has rules. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "from": {
      "anyOf": [
        {
          "$ref": "#/$defs/RowRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "A row to copy the cells of, by name or id. Default: the row's own cells, or the design's\ncurrent values for a new row."
    },
    "index": {
      "description": "Move the row, which must exist, to this place in the table (0 is the first row); the other\nrows keep their order. `from`, `values` and `rename` are then not used. Default: the row\nstays where it is.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "anyOf": [
        {
          "maxLength": 128,
          "minLength": 1,
          "type": "string"
        },
        {
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "The row, by name (1 to 128 bytes once spaces at either end are dropped) or by id. A name the\ntable doesn't have adds a row (at most 2000); an id must be one of its rows."
    },
    "rename": {
      "description": "A new name for the row, which must exist: 1 to 128 bytes once spaces at either end are\ndropped, not another row's.",
      "maxLength": 128,
      "minLength": 1,
      "type": "string"
    },
    "reply": {
      "anyOf": [
        {
          "$ref": "#/$defs/RowReplyKind"
        },
        {
          "type": "null"
        }
      ],
      "description": "What the edit replies with: `full`, the whole table as `config.table` gives it, or\n`short`, an acknowledgment of the one row whose size doesn't grow with the table (for a\nscript that adds many rows). Default: full."
    },
    "values": {
      "additionalProperties": {
        "type": [
          "string",
          "boolean",
          "number",
          "object"
        ]
      },
      "description": "Cells to set, by column key as `config.table` lists it (`param:W`, `suppress:Block`, `suppress_joint:Angle1`, `suppress_occurrence:42`, `material:Body1`…), or by a parameter's, suppressed feature's, or suppressed joint's name. A cell is an expression for a parameter, true or false (suppressed) for a feature, occurrence or joint, a material's name for a material column, and a look's name or a look object for a look column; at most 4096 bytes. Each key must be a column the table has.",
      "type": "object"
    }
  },
  "required": [
    "name"
  ],
  "title": "ConfigRowEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`config.row\` returns: the whole table, or with \`reply: short\` an acknowledgment of the row.

- ` anyOf 1 ` — [` ConfigTableReply `](#output-json-schema-type-configtablereply): The whole table (the default).
- ` anyOf 2 ` — [` ConfigRowReply `](#output-json-schema-type-configrowreply): \`reply: short\`: the row edited.

### Referenced types

#### Output JSON Schema type ConfigRowReply

` object `

Compact acknowledgment of a configuration row edit (\`reply: short\`). Use config.table for cells.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` string \| null ` | Yes |  |  |
| ` deleted ` | ` boolean ` | Yes |  |  |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` index ` | ` integer \| null ` | Yes | Zero-based position after the edit; null for deletion. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` row_count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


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
    "ConfigRowReply": {
      "description": "Compact acknowledgment of a configuration row edit (`reply: short`). Use config.table for cells.",
      "properties": {
        "active": {
          "type": [
            "string",
            "null"
          ]
        },
        "deleted": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "index": {
          "description": "Zero-based position after the edit; null for deletion.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "name": {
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
        }
      },
      "required": [
        "id",
        "name",
        "index",
        "deleted",
        "row_count",
        "active"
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
      "$ref": "#/$defs/ConfigTableReply",
      "description": "The whole table (the default)."
    },
    {
      "$ref": "#/$defs/ConfigRowReply",
      "description": "`reply: short`: the row edited."
    }
  ],
  "description": "What `config.row` returns: the whole table, or with `reply: short` an acknowledgment of the row.",
  "title": "ConfigRowOutput"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name (a row's name, or its id from config.table); from? (row to copy, by name or id; default current values); values?: {column key: expression, suppression, material name, appearance name or Look object}; rename?; index? (move the row to this place, 0 = first); delete?: bool; reply?: full (default, the whole table) or short (the row only)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "configuration_table",
  "id": "config.row",
  "label": "Configuration Row",
  "panel": "",
  "params": "name (a row's name, or its id from config.table); from? (row to copy, by name or id; default current values); values?: {column key: expression, suppression, material name, appearance name or Look object}; rename?; index? (move the row to this place, 0 = first); delete?: bool; reply?: full (default, the whole table) or short (the row only)",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | output: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | input: modified, output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
