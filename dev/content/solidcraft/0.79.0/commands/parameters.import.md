{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "parameters.import",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/parameters.import.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/parameters.import.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/parameters.import.json)

## Input JSON Schema

What \`parameters.import\` takes, as the handler reads it: see \[\`ParamImportParams\`\].

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | No | A file to read the table from, in the same forms. Read when \`text\` isn't given. |  |
| ` text ` | ` string ` | No | The table as text: CSV with a header (\`name\`, \`expression\`, and optionally \`unit\` and \`comment\`), or JSON \`\[\{name, expression, unit?, comment?\}\]\`. When given, \`path\` isn't read. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "properties": {
        "text": {
          "type": "string"
        }
      },
      "required": [
        "text"
      ]
    },
    {
      "properties": {
        "path": {
          "type": "string"
        }
      },
      "required": [
        "path"
      ]
    }
  ],
  "description": "What `parameters.import` takes, as the handler reads it: see [`ParamImportParams`].",
  "properties": {
    "path": {
      "description": "A file to read the table from, in the same forms. Read when `text` isn't given.",
      "type": "string"
    },
    "text": {
      "description": "The table as text: CSV with a header (`name`, `expression`, and optionally `unit` and\n`comment`), or JSON `[{name, expression, unit?, comment?}]`. When given, `path` isn't\nread.",
      "type": "string"
    }
  },
  "title": "ParamImportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parameters.import\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` errors ` | ` array ` of ([` FailedFeature `](#output-json-schema-type-failedfeature)) | Yes | The features that failed to rebuild with them. |  |
| ` imported ` | ` array ` of (` string `) | Yes | The names of the parameters added, in order. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` mate_warnings ` | ` array ` of (` string `) | No | One line for each assembly joint (mate) that held before the import and no longer does: its name, the occurrences it joins and how far off it is, in the design's length unit. The import itself is kept. Left out when every joint still holds. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` errors `

- ` Array item ` — [` FailedFeature `](#output-json-schema-type-failedfeature)

### Structure: ` imported `

- ` Array item ` — ` string `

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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parameters.import` returns.",
  "properties": {
    "errors": {
      "description": "The features that failed to rebuild with them.",
      "items": {
        "$ref": "#/$defs/FailedFeature"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "imported": {
      "description": "The names of the parameters added, in order.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "mate_warnings": {
      "description": "One line for each assembly joint (mate) that held before the import and no longer does:\nits name, the occurrences it joins and how far off it is, in the design's length unit.\nThe import itself is kept. Left out when every joint still holds.",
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
  "required": [
    "imported",
    "errors"
  ],
  "title": "ParamImportResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
text: CSV (header with name, expression, unit?, comment?) or JSON [{name, expression, unit?, comment?}] | path; all or nothing → imported, errors, mate_warnings?: [one line for each assembly joint that held before and no longer does after the import: its name, the occurrences it joins and how far off it is, in the design's length unit; the import is kept; left out when every joint holds]
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "parameters.import",
  "label": "Import Parameters",
  "panel": "",
  "params": "text: CSV (header with name, expression, unit?, comment?) or JSON [{name, expression, unit?, comment?}] | path; all or nothing → imported, errors, mate_warnings?: [one line for each assembly joint that held before and no longer does after the import: its name, the occurrences it joins and how far off it is, in the design's length unit; the import is kept; left out when every joint holds]",
  "ribbon": [
    {
      "group": "Parameters",
      "in_menu": true,
      "label": "Import Parameters",
      "tab": "Manage"
    }
  ],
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
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
