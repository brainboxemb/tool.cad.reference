{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "parameters.export",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/parameters.export.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/parameters.export.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/parameters.export.json)

## Input JSON Schema

Export parameters as CSV or JSON text, and write it to a file when a path is given. By default the table holds only user parameters, ready for \`parameters.import\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` format ` | ` string \| null ` | No | \`csv\` or \`json\`, ignoring case. Default: \`json\` when \`path\` ends in \`.json\`, else \`csv\`. | default: ` null ` |
| ` include_model ` | ` boolean \| null ` | No | Also report sketch dimensions, named driven dimensions and feature inputs. Adds \`source\`, \`owner\` (sketch or feature name) and \`input\` (input label) to each row. Default: false. | default: ` null ` |
| ` path ` | ` string \| null ` | No | A file to write the text to. Default: none is written. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Export parameters as CSV or JSON text, and write it to a file when a path is given.\nBy default the table holds only user parameters, ready for `parameters.import`.",
  "properties": {
    "format": {
      "default": null,
      "description": "`csv` or `json`, ignoring case. Default: `json` when `path` ends in `.json`, else `csv`.",
      "type": [
        "string",
        "null"
      ]
    },
    "include_model": {
      "default": null,
      "description": "Also report sketch dimensions, named driven dimensions and feature inputs. Adds `source`,\n`owner` (sketch or feature name) and `input` (input label) to each row. Default: false.",
      "type": [
        "boolean",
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
| ` not_exported ` | ` integer ` | Yes | How many dimension parameters (a feature's inputs, a sketch's dimensions) the design has. Export writes user parameters only, so none of these is in \`text\` (#28815). | minimum: ` 0 `; format: ` "uint" ` |
| ` path ` | ` string \| null ` | Yes | The file written; \`null\` if none was. |  |
| ` text ` | ` string ` | Yes | The exported text. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | Set when no parameter was written although the design has dimension parameters: why the export is empty and what to do. |  |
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
    "not_exported": {
      "description": "How many dimension parameters (a feature's inputs, a sketch's dimensions) the design has.\nExport writes user parameters only, so none of these is in `text` (#28815).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "note": {
      "description": "Set when no parameter was written although the design has dimension parameters: why the\nexport is empty and what to do.",
      "type": [
        "string",
        "null"
      ]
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
    "text",
    "not_exported"
  ],
  "title": "ParamExportResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
format?: csv|json (default csv, or from the path), path?: write to a file, include_model?: bool (default false: user parameters only; true: also report sketch dimensions, named driven dimensions and feature inputs, with source, owner and input) → text, not_exported (dimension parameters left out), note (when nothing was written)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "parameters.export",
  "label": "Export Parameters",
  "panel": "",
  "params": "format?: csv|json (default csv, or from the path), path?: write to a file, include_model?: bool (default false: user parameters only; true: also report sketch dimensions, named driven dimensions and feature inputs, with source, owner and input) → text, not_exported (dimension parameters left out), note (when nothing was written)",
  "ribbon": [
    {
      "group": "Parameters",
      "in_menu": true,
      "label": "Export Parameters",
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
| 0.73.0 | metadata changed | input: modified, output: modified |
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
