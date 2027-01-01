{
  "referenceBackend": "solidcraft",
  "referenceCategory": "config",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "config.preview",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/config.preview.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/config.preview.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/config.preview.json)

## Input JSON Schema

Switch to a configuration row: its parameter values, suppressions, materials and appearances are set, and its rules run. Always switched to, so a row can be opened and fixed whatever fails in it (#28994): failing features in \`errors\`, and on the row (\`failures\`, \`warnings\`, \`sketches\`) also the joints it breaks, the face colours it can't place, and sketches that keep their last shape. \`refuse\_failures\` refuses such a row instead, changing nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` row ` | [` RowRef `](#input-json-schema-type-rowref) | Yes | The row, by name or by id. |  |
| ` refuse_failures ` | ` boolean ` | No | Refuse the switch, changing nothing, when a feature or sketch that builds now would fail in the row, as switching did before #28994. For a caller that must not leave the design on a row that fails, such as finishing an edit in place. | default: ` false ` |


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
  "description": "Switch to a configuration row: its parameter values, suppressions, materials and appearances\nare set, and its rules run. Always switched to, so a row can be opened and fixed whatever\nfails in it (#28994): failing features in `errors`, and on the row (`failures`, `warnings`,\n`sketches`) also the joints it breaks, the face colours it can't place, and sketches that\nkeep their last shape. `refuse_failures` refuses such a row instead, changing nothing.",
  "properties": {
    "refuse_failures": {
      "default": false,
      "description": "Refuse the switch, changing nothing, when a feature or sketch that builds now would fail\nin the row, as switching did before #28994. For a caller that must not leave the design\non a row that fails, such as finishing an edit in place.",
      "type": "boolean"
    },
    "row": {
      "$ref": "#/$defs/RowRef",
      "description": "The row, by name or by id."
    }
  },
  "required": [
    "row"
  ],
  "title": "ConfigRowParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`config.activate\` and \`config.preview\` return: the table after the switch, and what the switch did.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` string \| null ` | Yes | The active row's name, or \`null\`. |  |
| ` columns ` | ` array ` of (` string `) | Yes | Each column's key: \`param:\<name\>\`, \`suppress:\<feature\>\`, \`suppress\_joint:\<joint\>\`, \`suppress\_occurrence:\<id\>\`, or a material or appearance column's. |  |
| ` errors ` | ` array ` of (` string `) | Yes | The features that fail after the switch, \`\<name\>: \<error\>\` each, those that failed before included. |  |
| ` matches ` | ` boolean ` | Yes | Whether the design still has the active row's values. |  |
| ` rows ` | ` array ` of ([` ConfigTableRow `](#output-json-schema-type-configtablerow)) | Yes | The rows, in order. |  |
| ` rules ` | ` array<any> ` | Yes | The rules, in the order they run: \`\{id, name, enabled, condition, effect\}\` each. |  |
| ` style_error ` | ` string \| null ` | Yes | Why the style columns' state couldn't be worked out. |  |
| ` style_status ` | ` array \| null ` | Yes | Each style column's state, when it could be worked out. |  |
| ` styles ` | ` array<any> ` | Yes | Each style column's state after the switch. |  |
| ` targets ` | ` array ` of ([` ConfigTarget `](#output-json-schema-type-configtarget)) | Yes | Each column: its key, a label to show, and what it drives. |  |
| ` trace ` | ` array<any> ` | Yes | What each rule did. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` parameters ` | ` array \| null ` | No | For \`config.preview\`: the parameters as the row would set them, as \`parameters.list\` gives them. |  |
| ` preview ` | ` boolean \| null ` | No | For \`config.preview\`: always true. The design and its history are unchanged. |  |


### Structure: ` columns `

- ` Array item ` — ` string `

### Structure: ` errors `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` parameters `

- ` Array item ` — ` any `

### Structure: ` rows `

- ` Array item ` — [` ConfigTableRow `](#output-json-schema-type-configtablerow)

### Structure: ` rules `

- ` Array item ` — ` any `

### Structure: ` style_status `

- ` Array item ` — ` any `

### Structure: ` styles `

- ` Array item ` — ` any `

### Structure: ` targets `

- ` Array item ` — [` ConfigTarget `](#output-json-schema-type-configtarget)

### Structure: ` trace `

- ` Array item ` — ` any `

### Referenced types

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
  "description": "What `config.activate` and `config.preview` return: the table after the switch, and what the\nswitch did.",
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
    "errors": {
      "description": "The features that fail after the switch, `<name>: <error>` each, those that failed\nbefore included.",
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
    "parameters": {
      "description": "For `config.preview`: the parameters as the row would set them, as `parameters.list`\ngives them.",
      "items": true,
      "type": [
        "array",
        "null"
      ]
    },
    "preview": {
      "description": "For `config.preview`: always true. The design and its history are unchanged.",
      "type": [
        "boolean",
        "null"
      ]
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
    "styles": {
      "description": "Each style column's state after the switch.",
      "items": true,
      "type": "array"
    },
    "targets": {
      "description": "Each column: its key, a label to show, and what it drives.",
      "items": {
        "$ref": "#/$defs/ConfigTarget"
      },
      "type": "array"
    },
    "trace": {
      "description": "What each rule did.",
      "items": true,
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
    "style_error",
    "errors",
    "trace",
    "styles"
  ],
  "title": "ConfigActivation",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
row: a row's name, or its id from config.table — validates a rebuild without changing the design or history
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "config.preview",
  "label": "Preview Configuration",
  "panel": "",
  "params": "row: a row's name, or its id from config.table — validates a rebuild without changing the design or history",
  "ribbon": [
    {
      "group": "Configurations",
      "in_menu": true,
      "label": "Preview Configuration",
      "tab": "Manage"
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
| 0.74.0 | unchanged | output: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
