{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "parameters.users",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/parameters.users.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/parameters.users.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/parameters.users.json)

## Input JSON Schema

List what uses a parameter: other parameters, feature inputs, sketch dimensions, configurations, joints, rules and canvases, and the features it drives. Changes nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The parameter, by name: a user parameter, a dimension or a feature's named input. | minLength: ` 1 ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List what uses a parameter: other parameters, feature inputs, sketch dimensions,\nconfigurations, joints, rules and canvases, and the features it drives. Changes nothing.",
  "properties": {
    "name": {
      "description": "The parameter, by name: a user parameter, a dimension or a feature's named input.",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "name"
  ],
  "title": "ParamUsersParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parameters.users\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drives ` | ` array ` of ([` DrivenFeature `](#output-json-schema-type-drivenfeature)) | Yes | The features it drives, directly or through other parameters. |  |
| ` name ` | ` string ` | Yes | The parameter's name, spaces at either end dropped. |  |
| ` users ` | ` array ` of ([` ParameterUser `](#output-json-schema-type-parameteruser)) | Yes | What uses it directly. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` drives `

- ` Array item ` — [` DrivenFeature `](#output-json-schema-type-drivenfeature)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` users `

- ` Array item ` — [` ParameterUser `](#output-json-schema-type-parameteruser)

### Referenced types

#### Output JSON Schema type DrivenFeature

` object `

A feature a parameter drives.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ParameterUser

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

Something that uses a parameter.

- ` oneOf 1 ` — ` object `: Another parameter's expression (a stored one or a feature input).
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` name ` — ` string ` (required in this object)
    - ` type ` — ` "parameter" ` (required in this object)
- ` oneOf 2 ` — ` object `: A feature input (\`input\` is its label, e.g. \`Distance\`).
    - ` feature ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` input ` — ` string ` (required in this object)
    - ` name ` — ` string ` (required in this object)
    - ` type ` — ` "feature" ` (required in this object)
- ` oneOf 3 ` — ` object `: A sketch dimension (\`constraint\` is its id).
    - ` constraint ` — ` string ` (required in this object)
    - ` feature ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` name ` — ` string ` (required in this object)
    - ` type ` — ` "dimension" ` (required in this object)
- ` oneOf 4 ` — ` object `: A configured column or an expression saved in a configuration row.
    - ` column ` — ` string ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` row ` — ` string \| null ` (required in this object)
    - ` type ` — ` "configuration" ` (required in this object)
- ` oneOf 5 ` — ` object `: A joint's offset, angle or value, or a motion link's gear, rack or screw length (\`input\` says which).
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` input ` — ` string ` (required in this object)
    - ` joint ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` name ` — ` string ` (required in this object)
    - ` type ` — ` "joint" ` (required in this object)
- ` oneOf 6 ` — ` object `: A component's quantity in bills of materials (its \`bom\_quantity\`).
    - ` component ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` name ` — ` string ` (required in this object)
    - ` type ` — ` "quantity" ` (required in this object)
- ` oneOf 7 ` — ` object `: A sheet metal or plastic rule's value (\`kind\` says which, \`field\` which value).
    - ` field ` — ` string ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` string ` (required in this object)
    - ` name ` — ` string ` (required in this object)
    - ` type ` — ` "rule" ` (required in this object)
- ` oneOf 8 ` — ` object `: The plane a canvas lies on (\`input\` is its label, e.g. \`Offset\`).
    - ` canvas ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` input ` — ` string ` (required in this object)
    - ` name ` — ` string ` (required in this object)
    - ` type ` — ` "canvas" ` (required in this object)
- ` oneOf 9 ` — ` object `: The plane a mirrored occurrence is placed across (\`input\` is its label, e.g. \`Offset\`).
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` input ` — ` string ` (required in this object)
    - ` name ` — ` string ` (required in this object)
    - ` occurrence ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` type ` — ` "mirror" ` (required in this object)
- ` oneOf 10 ` — ` object `: An occurrence moved by an expression (\`input\` names the axis, e.g. \`translate y\`).
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` input ` — ` string ` (required in this object)
    - ` name ` — ` string ` (required in this object)
    - ` occurrence ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` type ` — ` "occurrence" ` (required in this object)
- ` oneOf 11 ` — ` object `: A saved plane's distance from its support.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` name ` — ` string ` (required in this object)
    - ` plane ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` section ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` type ` — ` "section" ` (required in this object)
- ` oneOf 12 ` — ` object `: A part number built from an expression (its \`part\_number\_expression\`): a component's, or the design's own (component 0).
    - ` component ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` name ` — ` string ` (required in this object)
    - ` type ` — ` "part_number" ` (required in this object)
- ` oneOf 13 ` — ` object `: A weld sized by an expression (\`field\` says which of its settings, e.g. \`size.a\`).
    - ` field ` — ` string ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` name ` — ` string ` (required in this object)
    - ` type ` — ` "weld" ` (required in this object)
    - ` weld ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `

### Exact Output JSON Schema

```json
{
  "$defs": {
    "DrivenFeature": {
      "description": "A feature a parameter drives.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The feature's id.",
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
    "ParameterUser": {
      "description": "Something that uses a parameter.",
      "oneOf": [
        {
          "description": "Another parameter's expression (a stored one or a feature input).",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "name": {
              "type": "string"
            },
            "type": {
              "const": "parameter",
              "type": "string"
            }
          },
          "required": [
            "type",
            "name"
          ],
          "type": "object"
        },
        {
          "description": "A feature input (`input` is its label, e.g. `Distance`).",
          "properties": {
            "feature": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "input": {
              "type": "string"
            },
            "name": {
              "type": "string"
            },
            "type": {
              "const": "feature",
              "type": "string"
            }
          },
          "required": [
            "type",
            "feature",
            "name",
            "input"
          ],
          "type": "object"
        },
        {
          "description": "A sketch dimension (`constraint` is its id).",
          "properties": {
            "constraint": {
              "type": "string"
            },
            "feature": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "name": {
              "type": "string"
            },
            "type": {
              "const": "dimension",
              "type": "string"
            }
          },
          "required": [
            "type",
            "feature",
            "name",
            "constraint"
          ],
          "type": "object"
        },
        {
          "description": "A configured column or an expression saved in a configuration row.",
          "properties": {
            "column": {
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "row": {
              "type": [
                "string",
                "null"
              ]
            },
            "type": {
              "const": "configuration",
              "type": "string"
            }
          },
          "required": [
            "type",
            "row",
            "column"
          ],
          "type": "object"
        },
        {
          "description": "A joint's offset, angle or value, or a motion link's gear, rack or screw length (`input`\nsays which).",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "input": {
              "type": "string"
            },
            "joint": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "name": {
              "type": "string"
            },
            "type": {
              "const": "joint",
              "type": "string"
            }
          },
          "required": [
            "type",
            "joint",
            "name",
            "input"
          ],
          "type": "object"
        },
        {
          "description": "A component's quantity in bills of materials (its `bom_quantity`).",
          "properties": {
            "component": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "name": {
              "type": "string"
            },
            "type": {
              "const": "quantity",
              "type": "string"
            }
          },
          "required": [
            "type",
            "component",
            "name"
          ],
          "type": "object"
        },
        {
          "description": "A sheet metal or plastic rule's value (`kind` says which, `field` which value).",
          "properties": {
            "field": {
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "type": "string"
            },
            "name": {
              "type": "string"
            },
            "type": {
              "const": "rule",
              "type": "string"
            }
          },
          "required": [
            "type",
            "kind",
            "name",
            "field"
          ],
          "type": "object"
        },
        {
          "description": "The plane a canvas lies on (`input` is its label, e.g. `Offset`).",
          "properties": {
            "canvas": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "input": {
              "type": "string"
            },
            "name": {
              "type": "string"
            },
            "type": {
              "const": "canvas",
              "type": "string"
            }
          },
          "required": [
            "type",
            "canvas",
            "name",
            "input"
          ],
          "type": "object"
        },
        {
          "description": "The plane a mirrored occurrence is placed across (`input` is its label, e.g. `Offset`).",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "input": {
              "type": "string"
            },
            "name": {
              "type": "string"
            },
            "occurrence": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": {
              "const": "mirror",
              "type": "string"
            }
          },
          "required": [
            "type",
            "occurrence",
            "name",
            "input"
          ],
          "type": "object"
        },
        {
          "description": "An occurrence moved by an expression (`input` names the axis, e.g. `translate y`).",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "input": {
              "type": "string"
            },
            "name": {
              "type": "string"
            },
            "occurrence": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": {
              "const": "occurrence",
              "type": "string"
            }
          },
          "required": [
            "type",
            "occurrence",
            "name",
            "input"
          ],
          "type": "object"
        },
        {
          "description": "A saved plane's distance from its support.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "name": {
              "type": "string"
            },
            "plane": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "section": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": {
              "const": "section",
              "type": "string"
            }
          },
          "required": [
            "type",
            "section",
            "name",
            "plane"
          ],
          "type": "object"
        },
        {
          "description": "A part number built from an expression (its `part_number_expression`): a component's, or\nthe design's own (component 0).",
          "properties": {
            "component": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "name": {
              "type": "string"
            },
            "type": {
              "const": "part_number",
              "type": "string"
            }
          },
          "required": [
            "type",
            "component",
            "name"
          ],
          "type": "object"
        },
        {
          "description": "A weld sized by an expression (`field` says which of its settings, e.g. `size.a`).",
          "properties": {
            "field": {
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "name": {
              "type": "string"
            },
            "type": {
              "const": "weld",
              "type": "string"
            },
            "weld": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "type",
            "weld",
            "name",
            "field"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parameters.users` returns.",
  "properties": {
    "drives": {
      "description": "The features it drives, directly or through other parameters.",
      "items": {
        "$ref": "#/$defs/DrivenFeature"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The parameter's name, spaces at either end dropped.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "users": {
      "description": "What uses it directly.",
      "items": {
        "$ref": "#/$defs/ParameterUser"
      },
      "type": "array"
    }
  },
  "required": [
    "name",
    "users",
    "drives"
  ],
  "title": "ParamUsersResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name → users (parameters, feature inputs, dimensions) and the features it drives
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "graph",
  "id": "parameters.users",
  "label": "Parameter Users",
  "panel": "",
  "params": "name → users (parameters, feature inputs, dimensions) and the features it drives",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
