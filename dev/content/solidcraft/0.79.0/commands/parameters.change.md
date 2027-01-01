{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "parameters.change",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/parameters.change.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/parameters.change.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/parameters.change.json)

## Input JSON Schema

What \`parameters.change\` takes, in the form it's read in: see \[\`ParamChangeParams\`\].

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changes ` | ` object ` | No | Several existing parameters at once, \`\{name: expression\}\`: they are checked together and the design is rebuilt once, all or nothing. Renaming isn't done this way. When given, no other key is read. |  |
| ` comment ` | ` string \| null ` | No | A note to show with the parameter. | default: ` null ` |
| ` delete ` | ` string \| null ` | No | Delete this user parameter (refused while something uses it). When given as text, no other key but \`changes\` is read. | default: ` null ` |
| ` expression ` | ` number \| string \| null ` | No | The new value: a number, or an expression as text (\`25 mm\`, \`W / 2\`). A text parameter's expression is its text, quotes round it optional, or a words expression it is built from (\`'STRIP-' + number(k, 0)\`). \`name = value\` renames the parameter to \`name\` and sets the value (or sets \`name\` when the value is just \`name\`). Needed unless \`new\_name\`, \`favorite\` or \`comment\` is given. | default: ` null ` |
| ` favorite ` | ` boolean \| null ` | No | List it with the favourites, first, or not. | default: ` null ` |
| ` name ` | ` string ` | No | The parameter to change, by name: a user parameter, a sketch dimension or a feature's named input. Spaces at either end are dropped. | minLength: ` 1 ` |
| ` new_name ` | ` string \| null ` | No | Rename the parameter: the expressions, feature inputs and dimensions that use it follow. With an \`expression\` the new value is set too. | default: ` null ` |
| ` unit ` | ` string \| null ` | No | The unit: a unit expressions know (\`mm\`, \`in\`, \`deg\`, \`kg\`, \`mm³\`, \`m²\`…; each is listed in docs/book/src/guide/parameters.md), \`""\` (no unit) or \`text\`. Default: the parameter's own, or for a new one its value's kind's unit, a length in the design's units. A sketch dimension keeps the one given, as a user parameter does. A feature's size has no unit of its own: a plain number is read in the one given, and another expression that would change with it is refused. | default: ` null ` |
| ` value ` | ` number \| string \| null ` | No | Another name for \`expression\`, read when \`expression\` isn't a number or text. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "changes"
      ]
    },
    {
      "properties": {
        "delete": {
          "type": "string"
        }
      },
      "required": [
        "delete"
      ]
    },
    {
      "anyOf": [
        {
          "properties": {
            "expression": {
              "type": [
                "number",
                "string"
              ]
            }
          },
          "required": [
            "expression"
          ]
        },
        {
          "properties": {
            "value": {
              "type": [
                "number",
                "string"
              ]
            }
          },
          "required": [
            "value"
          ]
        },
        {
          "required": [
            "new_name"
          ]
        },
        {
          "required": [
            "favorite"
          ]
        },
        {
          "required": [
            "comment"
          ]
        }
      ],
      "properties": {
        "name": {
          "type": "string"
        }
      },
      "required": [
        "name"
      ]
    }
  ],
  "description": "What `parameters.change` takes, in the form it's read in: see [`ParamChangeParams`].",
  "properties": {
    "changes": {
      "additionalProperties": {
        "type": [
          "number",
          "string"
        ]
      },
      "description": "Several existing parameters at once, `{name: expression}`: they are checked together and\nthe design is rebuilt once, all or nothing. Renaming isn't done this way. When given,\nno other key is read.",
      "minProperties": 1,
      "type": "object"
    },
    "comment": {
      "default": null,
      "description": "A note to show with the parameter.",
      "type": [
        "string",
        "null"
      ]
    },
    "delete": {
      "default": null,
      "description": "Delete this user parameter (refused while something uses it). When given as text, no\nother key but `changes` is read.",
      "type": [
        "string",
        "null"
      ]
    },
    "expression": {
      "default": null,
      "description": "The new value: a number, or an expression as text (`25 mm`, `W / 2`). A text\nparameter's expression is its text, quotes round it optional, or a words expression it is\nbuilt from (`'STRIP-' + number(k, 0)`). `name = value` renames\nthe parameter to `name` and sets the value (or sets `name` when the value is just\n`name`). Needed unless `new_name`, `favorite` or `comment` is given.",
      "type": [
        "number",
        "string",
        "null"
      ]
    },
    "favorite": {
      "default": null,
      "description": "List it with the favourites, first, or not.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "description": "The parameter to change, by name: a user parameter, a sketch dimension or a feature's\nnamed input. Spaces at either end are dropped.",
      "minLength": 1,
      "type": "string"
    },
    "new_name": {
      "default": null,
      "description": "Rename the parameter: the expressions, feature inputs and dimensions that use it follow.\nWith an `expression` the new value is set too.",
      "type": [
        "string",
        "null"
      ]
    },
    "unit": {
      "default": null,
      "description": "The unit: a unit expressions know (`mm`, `in`, `deg`, `kg`, `mm³`, `m²`…; each is listed in\ndocs/book/src/guide/parameters.md), `\"\"` (no unit) or `text`. Default: the parameter's own,\nor for a new one its value's kind's unit, a length in the design's units. A sketch\ndimension keeps the one given, as a user parameter does. A feature's size has no unit of its\nown: a plain number is read in the one given, and another expression that would change with\nit is refused.",
      "type": [
        "string",
        "null"
      ]
    },
    "value": {
      "default": null,
      "description": "Another name for `expression`, read when `expression` isn't a number or text.",
      "type": [
        "number",
        "string",
        "null"
      ]
    }
  },
  "title": "ParamChangeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parameters.change\` returns: one of three shapes, by what was asked.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` lost_with_copies ` | ` array ` of ([` LostWithCopy `](#output-json-schema-type-lostwithcopy)) | No | The sketch constraints and dimensions that were on copies a sketch pattern no longer makes after the change: they went with those copies. Left out when there is none. |  |
| ` mate_warnings ` | ` array ` of (` string `) | No | One line for each assembly joint (mate) that held before the change and no longer does: its name, the occurrences it joins and how far off it is, in the design's length unit. The change itself is kept. Left out when every joint still holds. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` lost_with_copies `

- ` Array item ` — [` LostWithCopy `](#output-json-schema-type-lostwithcopy)

### Structure: ` mate_warnings `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FailedFeature

` object `

A feature that failed to rebuild: its name and error.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it failed. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LostWithCopy

` object `

A constraint or dimension that went with a sketch pattern's copy.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | ` string ` | Yes | Its id. |  |
| ` type ` | ` string ` | Yes | What it was, such as \`Coincident\` or \`LinearDimension\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` sketch ` | ` string \| null ` | No | The name of the sketch it was in; left out for the sketch being edited. |  |


#### Output JSON Schema type ParamChangedOne

` object `

What changing one parameter returns.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` display_value ` | ` number \| null ` | Yes | Its value in its own unit; \`null\` if it can't be worked out. | format: ` "double" ` |
| ` errors ` | ` array ` of ([` FailedFeature `](#output-json-schema-type-failedfeature)) | Yes | The features that failed to rebuild. |  |
| ` expression ` | ` string \| null ` | Yes | The expression it has now; \`null\` when only its name, comment or favourite changed. |  |
| ` name ` | ` string ` | Yes | The parameter's name now. |  |
| ` recomputed ` | ` integer ` | Yes | How many features were rebuilt. | minimum: ` 0 `; format: ` "uint" ` |
| ` restored ` | ` integer ` | Yes | How many features reused an earlier result for the same inputs (a value set back). | minimum: ` 0 `; format: ` "uint" ` |
| ` value ` | ` number \| null ` | Yes | Its value in mm for a length, degrees for an angle, g for a mass, mm³ for a volume and mm² for an area, as in every reply; \`null\` if it can't be worked out. | format: ` "double" ` |
| ` changed_through ` | ` string \| null ` | No | Set when \`name = expression\` set the parameter that the changed value's expression named: the name asked for. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` renamed ` | [` ParamRename `](#output-json-schema-type-paramrename) \| ` null ` | No | Set when the parameter was renamed (\`new\_name\`, or \`name = expression\`). |  |
| ` switched ` | ` array ` of ([` SwitchedFeature `](#output-json-schema-type-switchedfeature)) | No | The features the configuration rules switched, when they did. |  |
| ` text ` | ` string \| null ` | No | A text parameter's text. |  |
| ` warnings ` | ` array ` of ([` WarnedFeature `](#output-json-schema-type-warnedfeature)) | No | The features whose warning the change gave, changed or ended, when there are any. |  |


#### Output JSON Schema type ParamRename

` object `

A parameter that was renamed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | ` string ` | Yes | The old name. |  |
| ` references_updated ` | ` integer ` | Yes | How many expressions, feature inputs and dimensions were changed to use the new name. | minimum: ` 0 `; format: ` "uint" ` |
| ` to ` | ` string ` | Yes | The new name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SwitchedFeature

` object `

A feature a configuration rule switched on or off.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes | The feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string \| null ` | Yes | Its name; \`null\` if it is gone. |  |
| ` suppressed ` | ` boolean ` | Yes | Whether it is suppressed now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type WarnedFeature

` object `

A feature whose warning a change changed: its name and its warning now.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` warning ` | ` string \| null ` | Yes | Its warning after the change; \`null\` when the change ended the warning it had. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FailedFeature": {
      "description": "A feature that failed to rebuild: its name and error.",
      "properties": {
        "error": {
          "description": "Why it failed.",
          "type": "string"
        },
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "error"
      ],
      "type": "object"
    },
    "LostWithCopy": {
      "description": "A constraint or dimension that went with a sketch pattern's copy.",
      "properties": {
        "constraint": {
          "description": "Its id.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "sketch": {
          "description": "The name of the sketch it was in; left out for the sketch being edited.",
          "type": [
            "string",
            "null"
          ]
        },
        "type": {
          "description": "What it was, such as `Coincident` or `LinearDimension`.",
          "type": "string"
        }
      },
      "required": [
        "constraint",
        "type"
      ],
      "type": "object"
    },
    "ParamChangedOne": {
      "description": "What changing one parameter returns.",
      "properties": {
        "changed_through": {
          "description": "Set when `name = expression` set the parameter that the changed value's expression named:\nthe name asked for.",
          "type": [
            "string",
            "null"
          ]
        },
        "display_value": {
          "description": "Its value in its own unit; `null` if it can't be worked out.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "errors": {
          "description": "The features that failed to rebuild.",
          "items": {
            "$ref": "#/$defs/FailedFeature"
          },
          "type": "array"
        },
        "expression": {
          "description": "The expression it has now; `null` when only its name, comment or favourite changed.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The parameter's name now.",
          "type": "string"
        },
        "recomputed": {
          "description": "How many features were rebuilt.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "renamed": {
          "anyOf": [
            {
              "$ref": "#/$defs/ParamRename"
            },
            {
              "type": "null"
            }
          ],
          "description": "Set when the parameter was renamed (`new_name`, or `name = expression`)."
        },
        "restored": {
          "description": "How many features reused an earlier result for the same inputs (a value set back).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "switched": {
          "description": "The features the configuration rules switched, when they did.",
          "items": {
            "$ref": "#/$defs/SwitchedFeature"
          },
          "type": "array"
        },
        "text": {
          "description": "A text parameter's text.",
          "type": [
            "string",
            "null"
          ]
        },
        "value": {
          "description": "Its value in mm for a length, degrees for an angle, g for a mass, mm³ for a volume and mm²\nfor an area, as in every reply; `null` if it can't be worked out.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "warnings": {
          "description": "The features whose warning the change gave, changed or ended, when there are any.",
          "items": {
            "$ref": "#/$defs/WarnedFeature"
          },
          "type": "array"
        }
      },
      "required": [
        "name",
        "expression",
        "value",
        "display_value",
        "recomputed",
        "restored",
        "errors"
      ],
      "type": "object"
    },
    "ParamRename": {
      "description": "A parameter that was renamed.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "description": "The old name.",
          "type": "string"
        },
        "references_updated": {
          "description": "How many expressions, feature inputs and dimensions were changed to use the new name.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "to": {
          "description": "The new name.",
          "type": "string"
        }
      },
      "required": [
        "from",
        "to",
        "references_updated"
      ],
      "type": "object"
    },
    "SwitchedFeature": {
      "description": "A feature a configuration rule switched on or off.",
      "properties": {
        "feature": {
          "description": "The feature's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "Its name; `null` if it is gone.",
          "type": [
            "string",
            "null"
          ]
        },
        "suppressed": {
          "description": "Whether it is suppressed now.",
          "type": "boolean"
        }
      },
      "required": [
        "feature",
        "name",
        "suppressed"
      ],
      "type": "object"
    },
    "WarnedFeature": {
      "description": "A feature whose warning a change changed: its name and its warning now.",
      "properties": {
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "warning": {
          "description": "Its warning after the change; `null` when the change ended the warning it had.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "feature",
        "warning"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "A parameter was deleted (`delete`).",
      "properties": {
        "deleted": {
          "description": "The deleted parameter's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "deleted"
      ],
      "type": "object"
    },
    {
      "description": "Several parameters were set (`changes`).",
      "properties": {
        "changed": {
          "additionalProperties": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "description": "Each changed parameter's value, in mm for a length, degrees for an angle, g for a mass,\nmm³ for a volume and mm² for an area; `null` where it can't be worked out.",
          "type": "object"
        },
        "errors": {
          "description": "The features that failed to rebuild.",
          "items": {
            "$ref": "#/$defs/FailedFeature"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "recomputed": {
          "description": "How many features were rebuilt.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "restored": {
          "description": "How many features reused an earlier result for the same inputs (a value set back).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "switched": {
          "description": "The features the configuration rules switched, when they did.",
          "items": {
            "$ref": "#/$defs/SwitchedFeature"
          },
          "type": "array"
        },
        "warnings": {
          "description": "The features whose warning the change gave, changed or ended, when there are any.",
          "items": {
            "$ref": "#/$defs/WarnedFeature"
          },
          "type": "array"
        }
      },
      "required": [
        "changed",
        "recomputed",
        "restored",
        "errors"
      ],
      "type": "object"
    },
    {
      "$ref": "#/$defs/ParamChangedOne",
      "description": "One parameter was changed."
    }
  ],
  "description": "What `parameters.change` returns: one of three shapes, by what was asked.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "lost_with_copies": {
      "description": "The sketch constraints and dimensions that were on copies a sketch pattern no longer makes\nafter the change: they went with those copies. Left out when there is none.",
      "items": {
        "$ref": "#/$defs/LostWithCopy"
      },
      "type": "array"
    },
    "mate_warnings": {
      "description": "One line for each assembly joint (mate) that held before the change and no longer does:\nits name, the occurrences it joins and how far off it is, in the design's length unit.\nThe change itself is kept. Left out when every joint still holds.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "ParamChanged",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name, expression (number or text, including a signed diameter taper ratio such as -1:10 for a two-line sketch angle), value?: another name for expression (read when expression is not given as a number or text), unit?: a unit expressions know (mm, in, deg, kg, mm³, m²…; every one is listed in docs/book/src/guide/parameters.md), "" or text (new parameters default to their value's kind's unit, a length the design's units; a sketch dimension keeps the one given, as a user parameter does; for a feature's size it goes with a plain number, and is refused where it would change another expression; a text parameter's expression is its text, quotes round it optional, or a words expression it is built from, which it follows: 'STRIP-' + number(k, 0); sketch texts' words are built from it), comment?, favorite?: bool, new_name?: rename (references follow; an expression `new = value` renames to `new` and sets value, or sets `new` when the expression is just `new`); or delete: name; or changes: {name: expression, …} (existing parameters, checked together and rebuilt once, all or nothing) → changed?: {name: value} (with changes), recomputed: features rebuilt, restored: features whose earlier result for the same inputs was reused (e.g. a value set back), warnings?: [{feature, warning}] (the features whose warning the change gave, changed or ended: the warning now, null when it ended), switched?: [{feature, name, suppressed}] (the configuration rules that switch a feature's suppression and read a parameter whose value changed run in their order, as on activation; driven parameters and restrictions wait for a configuration edit or activation), mate_warnings?: [one line for each assembly joint that held before and no longer does after the value changed: its name, the occurrences it joins and how far off it is, in the design's length unit; the change is kept; left out when every joint holds], lost_with_copies?: [{sketch, constraint, type}] (the sketch constraints and dimensions that were on copies a sketch pattern no longer makes: they went with the copies)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "params",
  "id": "parameters.change",
  "label": "Change Parameters",
  "panel": "MODIFY",
  "params": "name, expression (number or text, including a signed diameter taper ratio such as -1:10 for a two-line sketch angle), value?: another name for expression (read when expression is not given as a number or text), unit?: a unit expressions know (mm, in, deg, kg, mm³, m²…; every one is listed in docs/book/src/guide/parameters.md), \"\" or text (new parameters default to their value's kind's unit, a length the design's units; a sketch dimension keeps the one given, as a user parameter does; for a feature's size it goes with a plain number, and is refused where it would change another expression; a text parameter's expression is its text, quotes round it optional, or a words expression it is built from, which it follows: 'STRIP-' + number(k, 0); sketch texts' words are built from it), comment?, favorite?: bool, new_name?: rename (references follow; an expression `new = value` renames to `new` and sets value, or sets `new` when the expression is just `new`); or delete: name; or changes: {name: expression, …} (existing parameters, checked together and rebuilt once, all or nothing) → changed?: {name: value} (with changes), recomputed: features rebuilt, restored: features whose earlier result for the same inputs was reused (e.g. a value set back), warnings?: [{feature, warning}] (the features whose warning the change gave, changed or ended: the warning now, null when it ended), switched?: [{feature, name, suppressed}] (the configuration rules that switch a feature's suppression and read a parameter whose value changed run in their order, as on activation; driven parameters and restrictions wait for a configuration edit or activation), mate_warnings?: [one line for each assembly joint that held before and no longer does after the value changed: its name, the occurrences it joins and how far off it is, in the design's length unit; the change is kept; left out when every joint holds], lost_with_copies?: [{sketch, constraint, type}] (the sketch constraints and dimensions that were on copies a sketch pattern no longer makes: they went with the copies)",
  "ribbon": [
    {
      "group": "Configure",
      "in_menu": false,
      "label": "Parameters",
      "tab": "Model"
    },
    {
      "group": "Parameters",
      "in_menu": false,
      "label": "Parameters",
      "tab": "Manage"
    },
    {
      "group": "Configure",
      "in_menu": false,
      "label": "Parameters",
      "tab": "Sketch"
    },
    {
      "group": "Configure",
      "in_menu": false,
      "label": "Parameters",
      "tab": "Sheet Metal"
    },
    {
      "group": "Configure",
      "in_menu": false,
      "label": "Parameters",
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | output: modified |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | input: modified |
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
