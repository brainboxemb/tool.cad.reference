{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "parameters.list",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/parameters.list.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/parameters.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/parameters.list.json)

## Input JSON Schema

List the parameters: the user's, the sketch dimensions' and the feature inputs', favourites first, with each one's expression, value, uses and users, and any cycles. Changes nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` favorites ` | ` boolean \| null ` | No | Only the favourites. When true, \`filter\` isn't read. Default: false. | default: ` null ` |
| ` filter ` | ` string \| null ` | No | Which parameters, ignoring case: \`all\`, \`user\`, \`sketch\` (dimensions), \`driven\` (read-only driven sketch dimensions), \`feature\` (inputs), \`model\` (every one but the user's) or \`favorites\`. Anything else lists all. Default: all. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the parameters: the user's, the sketch dimensions' and the feature inputs', favourites\nfirst, with each one's expression, value, uses and users, and any cycles. Changes nothing.",
  "properties": {
    "favorites": {
      "default": null,
      "description": "Only the favourites. When true, `filter` isn't read. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "filter": {
      "default": null,
      "description": "Which parameters, ignoring case: `all`, `user`, `sketch` (dimensions), `driven` (read-only\ndriven sketch dimensions), `feature` (inputs), `model` (every one but the user's) or\n`favorites`. Anything else lists all. Default: all.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "ParamListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parameters.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes | How many there are. | minimum: ` 0 `; format: ` "uint" ` |
| ` cycles ` | ` array ` of (` string `) | Yes | The names whose expressions refer to themselves, directly or through others. |  |
| ` parameters ` | ` array ` of ([` ParameterRow `](#output-json-schema-type-parameterrow)) | Yes | The parameters listed, favourites first. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` cycles `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` parameters `

- ` Array item ` — [` ParameterRow `](#output-json-schema-type-parameterrow)

### Referenced types

#### Output JSON Schema type ParameterRow

` object `

One row of the parameters table.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` comment ` | ` string ` | Yes |  |  |
| ` display_value ` | ` number \| null ` | Yes | Its value in its own unit, as the Parameters window shows it. | format: ` "double" ` |
| ` error ` | ` string \| null ` | Yes | Why it can't be worked out, when it can't. |  |
| ` expression ` | ` string ` | Yes |  |  |
| ` favorite ` | ` boolean ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` source ` | ` string ` | Yes | \`user\`, \`sketch\` (a dimension), \`driven\` (a read-only driven sketch dimension) or \`feature\` (a feature's named input). |  |
| ` unit ` | ` string ` | Yes | Its unit; \`""\` for none, \`text\` for a text parameter. |  |
| ` used_by ` | ` array ` of (` string `) | Yes | The names whose expressions use it. |  |
| ` uses ` | ` array ` of (` string `) | Yes | The names its expression uses. |  |
| ` value ` | ` number \| null ` | Yes | Its value in mm for a length, degrees for an angle, g for a mass, mm³ for a volume and mm² for an area, whatever its own unit; \`null\` if it can't be worked out (a text parameter has none). | format: ` "double" ` |
| ` feature ` | ` string \| null ` | No | For a feature input or driven dimension: the feature or sketch name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` input ` | ` string \| null ` | No | For a feature input or driven dimension: the input's label. |  |
| ` read_only ` | ` boolean ` | No | True for read-only evaluated parameters (such as driven sketch dimensions). |  |
| ` text ` | ` string \| null ` | No | A text parameter's text. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ParameterRow": {
      "description": "One row of the parameters table.",
      "properties": {
        "comment": {
          "type": "string"
        },
        "display_value": {
          "description": "Its value in its own unit, as the Parameters window shows it.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "error": {
          "description": "Why it can't be worked out, when it can't.",
          "type": [
            "string",
            "null"
          ]
        },
        "expression": {
          "type": "string"
        },
        "favorite": {
          "type": "boolean"
        },
        "feature": {
          "description": "For a feature input or driven dimension: the feature or sketch name.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "input": {
          "description": "For a feature input or driven dimension: the input's label.",
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "type": "string"
        },
        "read_only": {
          "description": "True for read-only evaluated parameters (such as driven sketch dimensions).",
          "type": "boolean"
        },
        "source": {
          "description": "`user`, `sketch` (a dimension), `driven` (a read-only driven sketch dimension) or `feature` (a feature's named input).",
          "type": "string"
        },
        "text": {
          "description": "A text parameter's text.",
          "type": [
            "string",
            "null"
          ]
        },
        "unit": {
          "description": "Its unit; `\"\"` for none, `text` for a text parameter.",
          "type": "string"
        },
        "used_by": {
          "description": "The names whose expressions use it.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "uses": {
          "description": "The names its expression uses.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "value": {
          "description": "Its value in mm for a length, degrees for an angle, g for a mass, mm³ for a volume and mm²\nfor an area, whatever its own unit; `null` if it can't be worked out (a text parameter has\nnone).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "name",
        "expression",
        "unit",
        "value",
        "display_value",
        "error",
        "comment",
        "source",
        "favorite",
        "uses",
        "used_by"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parameters.list` returns.",
  "properties": {
    "count": {
      "description": "How many there are.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "cycles": {
      "description": "The names whose expressions refer to themselves, directly or through others.",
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
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "parameters": {
      "description": "The parameters listed, favourites first.",
      "items": {
        "$ref": "#/$defs/ParameterRow"
      },
      "type": "array"
    }
  },
  "required": [
    "parameters",
    "count",
    "cycles"
  ],
  "title": "ParamListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
favorites?: bool (only favourites), filter?: all|user|sketch|driven|feature|model|favorites → parameters (name, expression, unit, value (mm/deg in every reply), display_value (in its own unit), source, feature/input, comment, favorite, uses, used_by, read_only, error) and cycles
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "parameters.list",
  "label": "List Parameters",
  "panel": "",
  "params": "favorites?: bool (only favourites), filter?: all|user|sketch|driven|feature|model|favorites → parameters (name, expression, unit, value (mm/deg in every reply), display_value (in its own unit), source, feature/input, comment, favorite, uses, used_by, read_only, error) and cycles",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/parameters.list.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/parameters.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/parameters.list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/parameters.list.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/parameters.list.md) | metadata changed | input: modified, output: modified |
| [0.50.0](../../0.50.0/commands/parameters.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/parameters.list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/parameters.list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/parameters.list.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/parameters.list.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/parameters.list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
