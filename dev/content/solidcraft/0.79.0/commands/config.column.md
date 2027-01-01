{
  "referenceBackend": "solidcraft",
  "referenceCategory": "config",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "config.column",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/config.column.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/config.column.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/config.column.json)

## Input JSON Schema

Add a column to the configuration table, or delete one: give exactly one of \`param\`, \`feature\`, \`joint\`, \`occurrence\`, \`material\`, \`appearance\`, \`component\_appearance\`, \`face\_appearance\` and \`folder\`. An added column is filled in every row with the design's current value; the rows are checked against the table's rules afterwards. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearance ` | ` string ` | No | A body, by name: its look in each row. |  |
| ` component_appearance ` | [` ComponentKey `](#input-json-schema-type-componentkey) | No | A component, by name or id, or an occurrence by name (its component): its look in each row. |  |
| ` delete ` | ` boolean \| null ` | No | Delete the column instead of adding it. Default: false. | default: ` null ` |
| ` face_appearance ` | ` not specified ` \| ` not specified ` \| ` string ` | No | A face, whose look each row sets; to delete its column (with \`delete\`), the column's key as \`config.table\` lists it. |  |
| ` feature ` | [` FeatureKey `](#input-json-schema-type-featurekey) | No | A feature, by name or id (a name two features share is refused): whether each row suppresses it. |  |
| ` folder ` | [` FolderKey `](#input-json-schema-type-folderkey) | No | A timeline folder, by id or unique name: whether each row suppresses its features and joints. |  |
| ` joint ` | [` JointKey `](#input-json-schema-type-jointkey) | No | A joint, by id or name: whether each row suppresses it. |  |
| ` material ` | ` string ` | No | A body, by name: its material in each row. |  |
| ` occurrence ` | ` integer ` | No | An occurrence's placement id, to suppress just that copy in a row. | minimum: ` 0 `; format: ` "uint64" ` |
| ` param ` | ` string ` | No | A parameter, by name: its value in each row. |  |
| ` weld ` | ` integer \| null ` | No | A weld, by the id weld.create returned: whether each row suppresses it (#24180 W36). | minimum: ` 0 `; format: ` "uint64" ` |


### Structure: ` face_appearance `

- ` anyOf 1 ` — ` not specified ` \| ` not specified `: A face: \`\{body, point\}\` picks the face of the body (by name) at the point \[x, y, z\] (world, mm), which must be on a solid's face; or \`\{target\}\` gives a face column's target as \`config.table\` lists it.
    - ` body ` — ` string `
    - ` point ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` target ` — ` object `
    - ` anyOf 1 ` — ` not specified `
    - ` anyOf 2 ` — ` not specified `
- ` anyOf 2 ` — ` string `

### Referenced types

#### Input JSON Schema type ComponentKey

` string ` \| ` integer `

A component's name or id, or an occurrence's name (its component).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type FeatureKey

` string ` \| ` integer `

A feature's name or id.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type FolderKey

` string ` \| ` integer `

A timeline folder's id or unique name.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type JointKey

` string ` \| ` integer `

A joint's name or id.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentKey": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "A component's name or id, or an occurrence's name (its component)."
    },
    "FeatureKey": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "A feature's name or id."
    },
    "FolderKey": {
      "anyOf": [
        {
          "minLength": 1,
          "type": "string"
        },
        {
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "A timeline folder's id or unique name."
    },
    "JointKey": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "A joint's name or id."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Add a column to the configuration table, or delete one: give exactly one of `param`,\n`feature`, `joint`, `occurrence`, `material`, `appearance`, `component_appearance`, `face_appearance` and `folder`.\nAn added column is filled in every row with the design's current value; the rows are checked\nagainst the table's rules afterwards. One undo step.",
  "oneOf": [
    {
      "required": [
        "param"
      ]
    },
    {
      "required": [
        "feature"
      ]
    },
    {
      "required": [
        "joint"
      ]
    },
    {
      "required": [
        "occurrence"
      ]
    },
    {
      "required": [
        "material"
      ]
    },
    {
      "required": [
        "appearance"
      ]
    },
    {
      "required": [
        "component_appearance"
      ]
    },
    {
      "required": [
        "face_appearance"
      ]
    },
    {
      "required": [
        "folder"
      ]
    },
    {
      "required": [
        "weld"
      ]
    }
  ],
  "properties": {
    "appearance": {
      "description": "A body, by name: its look in each row.",
      "type": "string"
    },
    "component_appearance": {
      "$ref": "#/$defs/ComponentKey",
      "description": "A component, by name or id, or an occurrence by name (its component): its look in each row."
    },
    "delete": {
      "default": null,
      "description": "Delete the column instead of adding it. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "face_appearance": {
      "anyOf": [
        {
          "anyOf": [
            {
              "required": [
                "target"
              ]
            },
            {
              "required": [
                "body",
                "point"
              ]
            }
          ],
          "description": "A face: `{body, point}` picks the face of the body (by name) at the point [x, y, z] (world, mm), which must be on a solid's face; or `{target}` gives a face column's target as `config.table` lists it.",
          "properties": {
            "body": {
              "type": "string"
            },
            "point": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "target": {
              "type": "object"
            }
          },
          "type": "object"
        },
        {
          "type": "string"
        }
      ],
      "description": "A face, whose look each row sets; to delete its column (with `delete`), the column's key as `config.table` lists it."
    },
    "feature": {
      "$ref": "#/$defs/FeatureKey",
      "description": "A feature, by name or id (a name two features share is refused): whether each row suppresses it."
    },
    "folder": {
      "$ref": "#/$defs/FolderKey",
      "description": "A timeline folder, by id or unique name: whether each row suppresses its features and joints."
    },
    "joint": {
      "$ref": "#/$defs/JointKey",
      "description": "A joint, by id or name: whether each row suppresses it."
    },
    "material": {
      "description": "A body, by name: its material in each row.",
      "type": "string"
    },
    "occurrence": {
      "description": "An occurrence's placement id, to suppress just that copy in a row.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "param": {
      "description": "A parameter, by name: its value in each row.",
      "type": "string"
    },
    "weld": {
      "description": "A weld, by the id weld.create returned: whether each row suppresses it (#24180 W36).",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "ConfigColumnParams",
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
| ` columns ` | ` array ` of (` string `) | Yes | Each column's key: \`param:\<name\>\`, \`suppress:\<feature\>\`, \`suppress\_joint:\<joint\>\`, \`suppress\_occurrence:\<id\>\`, or a material or appearance column's. |  |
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
  "title": "ConfigTableReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
param? | feature? | joint? | occurrence? (id) | material? | appearance? | folder? (target name or id) | weld? (weld id); delete?: bool
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "configuration_table",
  "id": "config.column",
  "label": "Configuration Column",
  "panel": "",
  "params": "param? | feature? | joint? | occurrence? (id) | material? | appearance? | folder? (target name or id) | weld? (weld id); delete?: bool",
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
| 0.61.0 | unchanged | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified, output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
