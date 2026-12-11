{
  "referenceBackend": "solidcraft",
  "referenceCategory": "config",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "config.row",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/config.row.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/config.row.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/config.row.json)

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
| ` values ` | ` object ` | No | Cells to set, by column key as \`config.table\` lists it (\`param:W\`, \`suppress:Block\`, \`suppress\_joint:Angle1\`, \`material:Body1\`…), or by a parameter's, suppressed feature's, or suppressed joint's name. A cell is an expression for a parameter, true or false (suppressed) for a feature or joint, a material's name for a material column, and a look's name or a look object for a look column; at most 4096 bytes. Each key must be a column the table has. |  |


### Structure: ` from `

- ` anyOf 1 ` — [` RowRef `](#input-json-schema-type-rowref)
- ` anyOf 2 ` — ` null `

### Structure: ` name `

- ` anyOf 1 ` — ` string `: minLength: ` 1 `; maxLength: ` 128 `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `

### Referenced types

#### Input JSON Schema type RowRef

` string ` \| ` integer `

A configuration row: its name, or its id as \`config.table\` lists it.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `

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
    "values": {
      "additionalProperties": {
        "type": [
          "string",
          "boolean",
          "number",
          "object"
        ]
      },
      "description": "Cells to set, by column key as `config.table` lists it (`param:W`, `suppress:Block`, `suppress_joint:Angle1`, `material:Body1`…), or by a parameter's, suppressed feature's, or suppressed joint's name. A cell is an expression for a parameter, true or false (suppressed) for a feature or joint, a material's name for a material column, and a look's name or a look object for a look column; at most 4096 bytes. Each key must be a column the table has.",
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

What \`config.table\` and \`config.rules\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` string \| null ` | Yes | The active row's name, or \`null\`. |  |
| ` columns ` | ` array ` of (` string `) | Yes | Each column's key: \`param:\<name\>\`, \`suppress:\<feature\>\`, \`suppress\_joint:\<joint\>\`, or a material or appearance column's. |  |
| ` matches ` | ` boolean ` | Yes | Whether the design still has the active row's values. |  |
| ` rows ` | ` array ` of ([` ConfigTableRow `](#output-json-schema-type-configtablerow)) | Yes | The rows, in order. |  |
| ` rules ` | ` array<any> ` | Yes | The rules, in the order they run: \`\{id, name, enabled, condition, effect\}\` each. |  |
| ` style_error ` | ` string \| null ` | Yes | Why the style columns' state couldn't be worked out. |  |
| ` style_status ` | ` array \| null ` | Yes | Each style column's state, when it could be worked out. |  |
| ` targets ` | ` array ` of ([` ConfigTarget `](#output-json-schema-type-configtarget)) | Yes | Each column: its key, a label to show, and what it drives. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` columns `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` rows `

- ` Array item ` — [` ConfigTableRow `](#output-json-schema-type-configtablerow)

### Structure: ` rules `

- ` Array item ` — ` any `

### Structure: ` style_status `

- ` Array item ` — ` any `

### Structure: ` targets `

- ` Array item ` — [` ConfigTarget `](#output-json-schema-type-configtarget)

### Referenced types

#### Output JSON Schema type ConfigTableRow

` object `

One row of the table.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | Its fixed id: a rename keeps it. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` values ` | ` object ` | Yes | Its cell for each column, by column key. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
    "ConfigTableRow": {
      "description": "One row of the table.",
      "properties": {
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
        "values": {
          "additionalProperties": {
            "type": "string"
          },
          "description": "Its cell for each column, by column key.",
          "type": "object"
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
      "description": "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, or a\nmaterial or appearance column's.",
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
  "title": "ConfigTableReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name (a row's name, or its id from config.table); from? (row to copy, by name or id; default current values); values?: {column key: expression, suppression, material name, appearance name or Look object}; rename?; index? (move the row to this place, 0 = first); delete?: bool
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "configuration_table",
  "id": "config.row",
  "label": "Configuration Row",
  "panel": "",
  "params": "name (a row's name, or its id from config.table); from? (row to copy, by name or id; default current values); values?: {column key: expression, suppression, material name, appearance name or Look object}; rename?; index? (move the row to this place, 0 = first); delete?: bool",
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
| [0.61.0](../../0.61.0/commands/config.row.md) | metadata changed | input: modified, output: modified |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/config.row.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/config.row.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/config.row.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/config.row.md) | unchanged | input: modified, output: modified |
| [0.50.0](../../0.50.0/commands/config.row.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/config.row.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/config.row.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/config.row.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/config.row.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/config.row.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
