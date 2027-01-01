{
  "referenceBackend": "solidcraft",
  "referenceCategory": "generator",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "generator.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/generator.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/generator.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/generator.list.json)

## Input JSON Schema

List the generator packages installed for this user.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the generator packages installed for this user.",
  "title": "GeneratorListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`generator.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` generators ` | ` array ` of ([` GeneratorSummary `](#output-json-schema-type-generatorsummary)) | Yes |  |  |
| ` skipped ` | ` array ` of (` string `) | Yes | Folders that are not valid packages, with why. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` generators `

- ` Array item ` — [` GeneratorSummary `](#output-json-schema-type-generatorsummary)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` skipped `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type GeneratorSummary

` object `

One installed generator.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` author ` | ` string ` | Yes |  |  |
| ` description ` | ` string ` | Yes |  |  |
| ` id ` | ` string ` | Yes |  |  |
| ` license ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` path ` | ` string ` | Yes | The package folder. |  |
| ` prefixes ` | ` array ` of (` string `) | Yes | What every code starts with, for an index. |  |
| ` templates ` | ` array ` of (` string `) | Yes | Its ordering-code templates, as written. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` library ` | ` string \| null ` | No | Originating Parts Library id, absent for standalone packages. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "GeneratorSummary": {
      "description": "One installed generator.",
      "properties": {
        "author": {
          "type": "string"
        },
        "description": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "library": {
          "description": "Originating Parts Library id, absent for standalone packages.",
          "type": [
            "string",
            "null"
          ]
        },
        "license": {
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "path": {
          "description": "The package folder.",
          "type": "string"
        },
        "prefixes": {
          "description": "What every code starts with, for an index.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "templates": {
          "description": "Its ordering-code templates, as written.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "id",
        "name",
        "description",
        "license",
        "author",
        "path",
        "templates",
        "prefixes"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `generator.list` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "generators": {
      "items": {
        "$ref": "#/$defs/GeneratorSummary"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "skipped": {
      "description": "Folders that are not valid packages, with why.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "generators",
    "skipped"
  ],
  "title": "GeneratorListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → generators: [{id, name, description, license, author, path, templates, prefixes}] installed for this user, skipped: folders that are not valid packages, with why
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "generator.list",
  "label": "List Generators",
  "panel": "",
  "params": "no parameters → generators: [{id, name, description, license, author, path, templates, prefixes}] installed for this user, skipped: folders that are not valid packages, with why",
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
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
