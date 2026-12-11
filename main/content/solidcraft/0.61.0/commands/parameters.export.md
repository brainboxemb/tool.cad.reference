{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "parameters.export",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/parameters.export.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/parameters.export.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/parameters.export.json)

## Input JSON Schema

Export the user parameters as CSV or JSON text, and write it to a file when a path is given. Changes nothing in the design.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` format ` | ` string \| null ` | No | \`csv\` or \`json\`, ignoring case. Default: \`json\` when \`path\` ends in \`.json\`, else \`csv\`. | default: ` null ` |
| ` path ` | ` string \| null ` | No | A file to write the text to. Default: none is written. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Export the user parameters as CSV or JSON text, and write it to a file when a path is\ngiven. Changes nothing in the design.",
  "properties": {
    "format": {
      "default": null,
      "description": "`csv` or `json`, ignoring case. Default: `json` when `path` ends in `.json`, else `csv`.",
      "type": [
        "string",
        "null"
      ]
    },
    "path": {
      "default": null,
      "description": "A file to write the text to. Default: none is written.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "ParamExportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parameters.export\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` format ` | ` string ` | Yes | The format used, \`csv\` or \`json\`. |  |
| ` path ` | ` string \| null ` | Yes | The file written; \`null\` if none was. |  |
| ` text ` | ` string ` | Yes | The exported text. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parameters.export` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "description": "The format used, `csv` or `json`.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The file written; `null` if none was.",
      "type": [
        "string",
        "null"
      ]
    },
    "text": {
      "description": "The exported text.",
      "type": "string"
    }
  },
  "required": [
    "format",
    "path",
    "text"
  ],
  "title": "ParamExportResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
format?: csv|json (default csv, or from the path), path?: write to a file → text
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "parameters.export",
  "label": "Export Parameters",
  "panel": "",
  "params": "format?: csv|json (default csv, or from the path), path?: write to a file → text",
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
| [0.57.0](../../0.57.0/commands/parameters.export.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/parameters.export.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/parameters.export.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/parameters.export.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/parameters.export.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/parameters.export.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/parameters.export.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/parameters.export.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/parameters.export.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/parameters.export.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/parameters.export.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
