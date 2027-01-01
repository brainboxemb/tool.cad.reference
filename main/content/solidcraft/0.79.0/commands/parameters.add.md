{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "parameters.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/parameters.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/parameters.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/parameters.add.json)

## Input JSON Schema

Add a user parameter: a named number with a unit, or a named text. Features, sketches and other parameters can use it by name. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | A free user name or an existing namespace followed by a dot and a free name. Each segment starts with a letter or underscore. Reserved words and qualified coordinate suffixes .x and .y are unavailable. | minLength: ` 1 ` |
| ` comment ` | ` string \| null ` | No | A note to show with it. | default: ` null ` |
| ` expression ` | ` number \| string \| null ` | No | The value: a number, or an expression as text (\`25 mm\`, \`W / 2\`). For a text parameter, its text; quotes round it are optional. | default: ` null ` |
| ` favorite ` | ` boolean \| null ` | No | List it with the favourites, first. Default: false. | default: ` null ` |
| ` unit ` | ` string \| null ` | No | The unit: a unit expressions know (\`mm\`, \`in\`, \`deg\`, \`kg\`, \`mm³\`, \`m²\`…; each is listed in docs/book/src/guide/parameters.md), \`""\` (no unit) or \`text\` (a text parameter, whose expression is its text, or a words expression it is built from, such as \`'STRIP-' + number(k, 0)\`). Default: the expression's own unit, a length in the design's units. | default: ` null ` |
| ` value ` | ` number \| string \| null ` | No | Another name for \`expression\`, read when \`expression\` isn't a number or text. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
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
    }
  ],
  "description": "Add a user parameter: a named number with a unit, or a named text. Features, sketches and\nother parameters can use it by name. One undo step.",
  "properties": {
    "comment": {
      "default": null,
      "description": "A note to show with it.",
      "type": [
        "string",
        "null"
      ]
    },
    "expression": {
      "default": null,
      "description": "The value: a number, or an expression as text (`25 mm`, `W / 2`). For a text parameter, its text; quotes round it are optional.",
      "type": [
        "number",
        "string",
        "null"
      ]
    },
    "favorite": {
      "default": null,
      "description": "List it with the favourites, first. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "description": "A free user name or an existing namespace followed by a dot and a free name.\nEach segment starts with a letter or underscore. Reserved words and\nqualified coordinate suffixes .x and .y are unavailable.",
      "minLength": 1,
      "type": "string"
    },
    "unit": {
      "default": null,
      "description": "The unit: a unit expressions know (`mm`, `in`, `deg`, `kg`, `mm³`, `m²`…; each is listed in\ndocs/book/src/guide/parameters.md), `\"\"` (no unit) or `text` (a text parameter, whose\nexpression is its text, or a words expression it is built from, such as\n`'STRIP-' + number(k, 0)`). Default: the expression's own unit, a length in the design's units.",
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
  "required": [
    "name"
  ],
  "title": "ParamAddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parameters.add\` returns: the new parameter.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "A text parameter.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "text": {
          "description": "Its text.",
          "type": "string"
        },
        "unit": {
          "description": "Always `text`.",
          "type": "string"
        },
        "value": {
          "description": "Always `null`: a text has no number.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "unit",
        "text",
        "value"
      ],
      "type": "object"
    },
    {
      "description": "A number.",
      "properties": {
        "display_value": {
          "description": "Its value in its own unit; `null` if it can't be worked out.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "unit": {
          "description": "Its unit; `\"\"` for none.",
          "type": [
            "string",
            "null"
          ]
        },
        "value": {
          "description": "Its value in mm for a length, degrees for an angle, g for a mass, mm³ for a volume and\nmm² for an area, as in every reply; `null` if it can't be worked out.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "unit",
        "value",
        "display_value"
      ],
      "type": "object"
    }
  ],
  "description": "What `parameters.add` returns: the new parameter.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "name"
  ],
  "title": "ParamAdded",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name, expression, value?: another name for expression (read when expression is not given as a number or text), unit?: as parameters.change (text: a text parameter, its expression the text), comment?, favorite?: bool
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "new",
  "id": "parameters.add",
  "label": "Add User Parameter",
  "panel": "",
  "params": "name, expression, value?: another name for expression (read when expression is not given as a number or text), unit?: as parameters.change (text: a text parameter, its expression the text), comment?, favorite?: bool",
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
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | input: modified |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | input: modified, output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
