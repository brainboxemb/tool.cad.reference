{
  "referenceBackend": "solidcraft",
  "referenceCategory": "generator",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "generator.parse",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/generator.parse.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/generator.parse.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/generator.parse.json)

## Input JSON Schema

Read an ordering code with a generator and say what it means, without changing the design. A code the generator refuses is an answer (\`ok\` false), not an error.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` code ` | ` string ` | Yes | The ordering code, at most 128 characters. Case and separators are ignored. |  |
| ` generator ` | ` string ` | Yes | The generator: an installed package's id, or the path of its folder (or its \`generator.toml\`). |  |
| ` options ` | ` object \| null ` | No | Choices the code does not carry (the caps a rail is ordered with, say), as an object. They reach the generator's script as \`fields.options\`. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read an ordering code with a generator and say what it means, without changing the design. A\ncode the generator refuses is an answer (`ok` false), not an error.",
  "properties": {
    "code": {
      "description": "The ordering code, at most 128 characters. Case and separators are ignored.",
      "type": "string"
    },
    "generator": {
      "description": "The generator: an installed package's id, or the path of its folder (or its\n`generator.toml`).",
      "type": "string"
    },
    "options": {
      "additionalProperties": true,
      "description": "Choices the code does not carry (the caps a rail is ordered with, say), as an object. They\nreach the generator's script as `fields.options`.",
      "type": [
        "object",
        "null"
      ]
    }
  },
  "required": [
    "generator",
    "code"
  ],
  "title": "GeneratorParseParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`generator.parse\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` code ` | ` string ` | Yes | The code in the template's own spelling (as typed when refused). |  |
| ` generator ` | ` string ` | Yes | The generator's id. |  |
| ` ok ` | ` boolean ` | Yes | Whether the code was accepted. |  |
| ` configuration ` | ` string \| null ` | No | The configuration row to select. |  |
| ` description ` | ` string \| null ` | No | The part's description. |  |
| ` fields ` | ` object \| null ` | No | What the code says, field by field. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` message ` | ` string \| null ` | No | When refused: the generator's own words. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` parameters ` | ` object ` | No | The values for the design's parameters, as expressions. |  |
| ` provenance ` | [` GeneratorProvenance `](#output-json-schema-type-generatorprovenance) \| ` null ` | No |  |  |
| ` reason ` | ` string \| null ` | No | When refused: \`invalid\`, \`not\_modelled\`, \`limit\` or \`error\`. |  |
| ` template ` | ` string \| null ` | No | The template that read it, as written. |  |
| ` warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` provenance `

- ` anyOf 1 ` — [` GeneratorProvenance `](#output-json-schema-type-generatorprovenance)
- ` anyOf 2 ` — ` null `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type GeneratorProvenance

` object `

Where a configuration row's numbers come from.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` row ` | ` string ` | Yes | The configuration row. |  |
| ` source ` | ` string ` | Yes | The source document or catalogue. |  |
| ` status ` | ` string ` | Yes | \`verified\`, \`needs\_review\` or \`not\_modelled\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string ` | No |  |  |
| ` page ` | ` string \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "GeneratorProvenance": {
      "description": "Where a configuration row's numbers come from.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "note": {
          "type": "string"
        },
        "page": {
          "type": [
            "string",
            "null"
          ]
        },
        "row": {
          "description": "The configuration row.",
          "type": "string"
        },
        "source": {
          "description": "The source document or catalogue.",
          "type": "string"
        },
        "status": {
          "description": "`verified`, `needs_review` or `not_modelled`.",
          "type": "string"
        }
      },
      "required": [
        "row",
        "source",
        "status"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `generator.parse` returns.",
  "properties": {
    "code": {
      "description": "The code in the template's own spelling (as typed when refused).",
      "type": "string"
    },
    "configuration": {
      "description": "The configuration row to select.",
      "type": [
        "string",
        "null"
      ]
    },
    "description": {
      "description": "The part's description.",
      "type": [
        "string",
        "null"
      ]
    },
    "fields": {
      "additionalProperties": true,
      "description": "What the code says, field by field.",
      "type": [
        "object",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "generator": {
      "description": "The generator's id.",
      "type": "string"
    },
    "message": {
      "description": "When refused: the generator's own words.",
      "type": [
        "string",
        "null"
      ]
    },
    "ok": {
      "description": "Whether the code was accepted.",
      "type": "boolean"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "parameters": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "The values for the design's parameters, as expressions.",
      "type": "object"
    },
    "provenance": {
      "anyOf": [
        {
          "$ref": "#/$defs/GeneratorProvenance"
        },
        {
          "type": "null"
        }
      ]
    },
    "reason": {
      "description": "When refused: `invalid`, `not_modelled`, `limit` or `error`.",
      "type": [
        "string",
        "null"
      ]
    },
    "template": {
      "description": "The template that read it, as written.",
      "type": [
        "string",
        "null"
      ]
    },
    "warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "ok",
    "generator",
    "code"
  ],
  "title": "GeneratorParseResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
generator: an installed package's id or its folder; code: the ordering code; options?: choices the code does not carry, passed to the script as fields.options → ok, reason? (invalid | not_modelled | limit | error), message? (the generator's own words), generator, code (in the template's spelling), template?, fields?, configuration? (the row to select), parameters (name: expression), description?, provenance? ({row, source, page?, status}), warnings. A refused code is an answer, not an error. Never changes the design
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "generator.parse",
  "label": "Read Ordering Code",
  "panel": "",
  "params": "generator: an installed package's id or its folder; code: the ordering code; options?: choices the code does not carry, passed to the script as fields.options → ok, reason? (invalid | not_modelled | limit | error), message? (the generator's own words), generator, code (in the template's spelling), template?, fields?, configuration? (the row to select), parameters (name: expression), description?, provenance? ({row, source, page?, status}), warnings. A refused code is an answer, not an error. Never changes the design",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
