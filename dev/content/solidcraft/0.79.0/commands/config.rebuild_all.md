{
  "referenceBackend": "solidcraft",
  "referenceCategory": "config",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "config.rebuild_all",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/config.rebuild_all.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/config.rebuild_all.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/config.rebuild_all.json)

## Input JSON Schema

Rebuild every configuration row on a copy of the design, one after another, and remember on each row the features and sketches that fail in it (the table's \`failures\`). The design and its history are unchanged.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rebuild every configuration row on a copy of the design, one after another, and remember on\neach row the features and sketches that fail in it (the table's `failures`). The design and\nits history are unchanged.",
  "title": "ConfigRebuildAllParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`config.rebuild\_all\` returns: the table with each row's \`failures\`, \`warnings\` and \`sketches\`, and how many rows have failures and how many other problems only.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` string \| null ` | Yes | The active row's name, or \`null\`. |  |
| ` columns ` | ` array ` of (` string `) | Yes | Each column's key: \`param:\<name\>\`, \`suppress:\<feature\>\`, \`suppress\_joint:\<joint\>\`, \`suppress\_occurrence:\<id\>\`, or a material or appearance column's. |  |
| ` failed ` | ` integer ` | Yes | How many rows fail to rebuild. | minimum: ` 0 `; format: ` "uint" ` |
| ` matches ` | ` boolean ` | Yes | Whether the design still has the active row's values. |  |
| ` rows ` | ` array ` of ([` ConfigTableRow `](#output-json-schema-type-configtablerow)) | Yes | The rows, in order. |  |
| ` rules ` | ` array<any> ` | Yes | The rules, in the order they run: \`\{id, name, enabled, condition, effect\}\` each. |  |
| ` style_error ` | ` string \| null ` | Yes | Why the style columns' state couldn't be worked out. |  |
| ` style_status ` | ` array \| null ` | Yes | Each style column's state, when it could be worked out. |  |
| ` targets ` | ` array ` of ([` ConfigTarget `](#output-json-schema-type-configtarget)) | Yes | Each column: its key, a label to show, and what it drives. |  |
| ` warned ` | ` integer ` | Yes | How many rows build, but with feature warnings or unsolved sketches. | minimum: ` 0 `; format: ` "uint" ` |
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
  "description": "What `config.rebuild_all` returns: the table with each row's `failures`, `warnings` and\n`sketches`, and how many rows have failures and how many other problems only.",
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
    "failed": {
      "description": "How many rows fail to rebuild.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    },
    "warned": {
      "description": "How many rows build, but with feature warnings or unsolved sketches.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    "failed",
    "warned"
  ],
  "title": "ConfigRebuildAll",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ the table, each row with what fails to rebuild in it (failures), features built with warnings (warnings) and unsolved sketches (sketches), how many rows fail (failed) and how many only warn (warned); the design and history are unchanged
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "compute",
  "id": "config.rebuild_all",
  "label": "Rebuild All Configurations",
  "panel": "",
  "params": "→ the table, each row with what fails to rebuild in it (failures), features built with warnings (warnings) and unsolved sketches (sketches), how many rows fail (failed) and how many only warn (warned); the design and history are unchanged",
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
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
