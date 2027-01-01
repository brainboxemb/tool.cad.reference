{
  "referenceBackend": "solidcraft",
  "referenceCategory": "config",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "config.configure",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/config.configure.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/config.configure.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/config.configure.json)

## Input JSON Schema

Add columns to the configuration table: parameters, feature, occurrence and joint suppressions, and bodies' and components' materials and looks, each filled in every row with the design's current value. A column the table has is left as it is. With no rows yet, a "Default" row takes the current values and becomes the active row. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearances ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | Bodies whose look to configure, by name. |  |
| ` component_appearances ` | ` array ` of ([` ComponentKey `](#input-json-schema-type-componentkey)) | No | Components whose look to configure: each a component's name or id, or an occurrence's name (its component). At most 500. | maxItems: ` 500 ` |
| ` face_appearances ` | ` array ` of (` not specified ` \| ` not specified `) | No | Faces whose look to configure, each picked as \`face\_appearance\` is for \`config.column\` (not by a column key). At most 500. | maxItems: ` 500 ` |
| ` features ` | [` FeatureKey `](#input-json-schema-type-featurekey) \| ` array ` of ([` FeatureKey `](#input-json-schema-type-featurekey)) | No | Features whose suppression to configure, each by name or id (a name two features share is refused). |  |
| ` folders ` | ` array ` of ([` FolderKey `](#input-json-schema-type-folderkey)) | No | Timeline folders whose suppression to configure: each a folder's id or unique name. At most 500. | maxItems: ` 500 ` |
| ` joints ` | ` array ` of ([` JointKey `](#input-json-schema-type-jointkey)) | No | Joints whose suppression to configure, each by id or name. At most 500. | maxItems: ` 500 ` |
| ` materials ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | Bodies whose material to configure, by name. |  |
| ` occurrences ` | ` array ` of (` integer `) | No | Occurrences whose suppression to configure, by placement id. At most 500. | maxItems: ` 500 ` |
| ` params ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | Parameters to configure, by name, as \`parameters.list\` gives them. |  |
| ` welds ` | ` array \| null ` | No | Welds whose suppression to configure, each by the id weld.create returned. At most 500. | default: ` null ` |


### Structure: ` appearances `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` component_appearances `

- ` Array item ` — [` ComponentKey `](#input-json-schema-type-componentkey)

### Structure: ` face_appearances `

- ` Array item ` — ` not specified ` \| ` not specified `: A face: \`\{body, point\}\` picks the face of the body (by name) at the point \[x, y, z\] (world, mm), which must be on a solid's face; or \`\{target\}\` gives a face column's target as \`config.table\` lists it.
    - ` body ` — ` string `
    - ` point ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` target ` — ` object `
    - ` anyOf 1 ` — ` not specified `
    - ` anyOf 2 ` — ` not specified `

### Structure: ` features `

- ` anyOf 1 ` — [` FeatureKey `](#input-json-schema-type-featurekey)
- ` anyOf 2 ` — ` array ` of ([` FeatureKey `](#input-json-schema-type-featurekey)): maxItems: ` 10000 `
    - ` Array item ` — [` FeatureKey `](#input-json-schema-type-featurekey)

### Structure: ` folders `

- ` Array item ` — [` FolderKey `](#input-json-schema-type-folderkey)

### Structure: ` joints `

- ` Array item ` — [` JointKey `](#input-json-schema-type-jointkey)

### Structure: ` materials `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` occurrences `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` params `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` welds `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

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

#### Input JSON Schema type NameList

` string ` \| ` array ` of (` string `)

A name, or a list of names (at most 10000).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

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
    },
    "NameList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names (at most 10000)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Add columns to the configuration table: parameters, feature, occurrence and joint suppressions, and bodies' and\ncomponents' materials and looks, each filled in every row with the design's current value. A\ncolumn the table has is left as it is. With no rows yet, a \"Default\" row takes the current\nvalues and becomes the active row. One undo step.",
  "properties": {
    "appearances": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Bodies whose look to configure, by name."
    },
    "component_appearances": {
      "description": "Components whose look to configure: each a component's name or id, or an occurrence's name\n(its component). At most 500.",
      "items": {
        "$ref": "#/$defs/ComponentKey"
      },
      "maxItems": 500,
      "type": "array"
    },
    "face_appearances": {
      "description": "Faces whose look to configure, each picked as `face_appearance` is for `config.column`\n(not by a column key). At most 500.",
      "items": {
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
      "maxItems": 500,
      "type": "array"
    },
    "features": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureKey"
        },
        {
          "items": {
            "$ref": "#/$defs/FeatureKey"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "Features whose suppression to configure, each by name or id (a name two features share is\nrefused)."
    },
    "folders": {
      "description": "Timeline folders whose suppression to configure: each a folder's id or unique name. At most 500.",
      "items": {
        "$ref": "#/$defs/FolderKey"
      },
      "maxItems": 500,
      "type": "array"
    },
    "joints": {
      "description": "Joints whose suppression to configure, each by id or name. At most 500.",
      "items": {
        "$ref": "#/$defs/JointKey"
      },
      "maxItems": 500,
      "type": "array"
    },
    "materials": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Bodies whose material to configure, by name."
    },
    "occurrences": {
      "description": "Occurrences whose suppression to configure, by placement id. At most 500.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 500,
      "type": "array"
    },
    "params": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Parameters to configure, by name, as `parameters.list` gives them."
    },
    "welds": {
      "default": null,
      "description": "Welds whose suppression to configure, each by the id weld.create returned. At most 500.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "title": "ConfigConfigureParams",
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
params?: [parameter names]; features?: [feature names or ids]; joints?: [joint ids or names]; occurrences?: [placement ids]; materials?: [body names]; appearances?: [body names]; folders?: [folder ids or names]; welds?: [weld ids] (columns to add; with no rows yet, a "Default" row takes the current values)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "params",
  "id": "config.configure",
  "label": "Configure",
  "panel": "CONFIGURE",
  "params": "params?: [parameter names]; features?: [feature names or ids]; joints?: [joint ids or names]; occurrences?: [placement ids]; materials?: [body names]; appearances?: [body names]; folders?: [folder ids or names]; welds?: [weld ids] (columns to add; with no rows yet, a \"Default\" row takes the current values)",
  "ribbon": [
    {
      "group": "Configure",
      "in_menu": true,
      "label": "Configure",
      "tab": "Model"
    },
    {
      "group": "Configurations",
      "in_menu": false,
      "label": "Configure",
      "tab": "Manage"
    },
    {
      "group": "Configure",
      "in_menu": true,
      "label": "Configure",
      "tab": "Sketch"
    },
    {
      "group": "Configure",
      "in_menu": true,
      "label": "Configure",
      "tab": "Sheet Metal"
    },
    {
      "group": "Configure",
      "in_menu": true,
      "label": "Configure",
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
| 0.74.0 | unchanged | output: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified |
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
