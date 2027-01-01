{
  "referenceBackend": "solidcraft",
  "referenceCategory": "config",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "config.activate",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/config.activate.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/config.activate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/config.activate.json)

## Input JSON Schema

Activate a configuration, optionally returning only its active row, errors and body changes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` row ` | [` RowRef `](#input-json-schema-type-rowref) | Yes | The row, by name or by id. |  |
| ` refuse_failures ` | ` boolean ` | No | Refuse the switch, changing nothing, when a feature or sketch that builds now would fail in the row, as switching did before #28994. For a caller that must not leave the design on a row that fails, such as finishing an edit in place. | default: ` false ` |
| ` reply ` | [` RowReplyKind `](#input-json-schema-type-rowreplykind) \| ` null ` | No | \`short\` omits the table, rule trace and style records. Default: full. |  |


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
  "description": "Activate a configuration, optionally returning only its active row, errors and body changes.",
  "properties": {
    "refuse_failures": {
      "default": false,
      "description": "Refuse the switch, changing nothing, when a feature or sketch that builds now would fail\nin the row, as switching did before #28994. For a caller that must not leave the design\non a row that fails, such as finishing an edit in place.",
      "type": "boolean"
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
      "description": "`short` omits the table, rule trace and style records. Default: full."
    },
    "row": {
      "$ref": "#/$defs/RowRef",
      "description": "The row, by name or by id."
    }
  },
  "required": [
    "row"
  ],
  "title": "ConfigActivateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`config.activate\` returns: the full activation by default, or its essential results.

- ` anyOf 1 ` — [` ConfigActivation `](#output-json-schema-type-configactivation)
- ` anyOf 2 ` — [` ConfigActivationSummary `](#output-json-schema-type-configactivationsummary)

### Referenced types

#### Output JSON Schema type ConfigActivation

` object `

What \`config.activate\` and \`config.preview\` return: the table after the switch, and what the switch did.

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


#### Output JSON Schema type ConfigActivationSummary

` object `

The activated row and its failures, without repeating the configuration table.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` string \| null ` | Yes | The active row's name, or null. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Existing solids whose exact geometry or topology differs, and mesh bodies whose held shape was replaced. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes |  |  |
| ` errors ` | ` array ` of (` string `) | Yes | The same feature failures as the full activation reply. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes |  |  |
| ` row_count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` failures ` | ` array ` of (` string `) | No | Features and sketches that failed: nothing built. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` sketches ` | ` array ` of (` string `) | No | Sketches that couldn't be solved and kept their last shape, or have a warning. |  |
| ` style_error ` | ` string \| null ` | No | Why the style columns could not be applied, when present. |  |
| ` warnings ` | ` array ` of (` string `) | No | Features that built with a warning, such as a fillet reduced to fit. |  |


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
    "ConfigActivation": {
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
      "type": "object"
    },
    "ConfigActivationSummary": {
      "description": "The activated row and its failures, without repeating the configuration table.",
      "properties": {
        "active": {
          "description": "The active row's name, or null.",
          "type": [
            "string",
            "null"
          ]
        },
        "changed_bodies": {
          "description": "Existing solids whose exact geometry or topology differs, and mesh bodies whose held shape was replaced.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "created_bodies": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "errors": {
          "description": "The same feature failures as the full activation reply.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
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
        "param_warnings": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "removed_bodies": {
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
        "sketches": {
          "description": "Sketches that couldn't be solved and kept their last shape, or have a warning.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "style_error": {
          "description": "Why the style columns could not be applied, when present.",
          "type": [
            "string",
            "null"
          ]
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
        "active",
        "row_count",
        "errors",
        "created_bodies",
        "changed_bodies",
        "removed_bodies"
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
      "$ref": "#/$defs/ConfigActivation"
    },
    {
      "$ref": "#/$defs/ConfigActivationSummary"
    }
  ],
  "description": "What `config.activate` returns: the full activation by default, or its essential results.",
  "title": "ConfigActivationOutput"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
row: a row's name, or its id from config.table — sets its parameter values and suppressions; feature failures are listed in errors; refuse_failures?: true to refuse a failing row; reply?: full (default) or short (active row, row_count, errors, row diagnostics and created/changed/removed body names)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "activate",
  "id": "config.activate",
  "label": "Activate Configuration",
  "panel": "",
  "params": "row: a row's name, or its id from config.table — sets its parameter values and suppressions; feature failures are listed in errors; refuse_failures?: true to refuse a failing row; reply?: full (default) or short (active row, row_count, errors, row diagnostics and created/changed/removed body names)",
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
