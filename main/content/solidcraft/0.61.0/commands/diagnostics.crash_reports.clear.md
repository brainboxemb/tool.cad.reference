{
  "referenceBackend": "solidcraft",
  "referenceCategory": "diagnostics",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "diagnostics.crash_reports.clear",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/diagnostics.crash_reports.clear.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/diagnostics.crash_reports.clear.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/diagnostics.crash_reports.clear.json)

## Input JSON Schema

Delete one crash report, or all of them.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string \| null ` | No | The report to delete, as \`diagnostics.crash\_reports\` lists it. Default: every report. An id that names no report deletes nothing. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete one crash report, or all of them.",
  "properties": {
    "id": {
      "default": null,
      "description": "The report to delete, as `diagnostics.crash_reports` lists it. Default: every report. An\nid that names no report deletes nothing.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "CrashReportsClearParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`diagnostics.crash\_reports.clear\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` integer ` | Yes | How many reports were deleted. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `diagnostics.crash_reports.clear` returns.",
  "properties": {
    "deleted": {
      "description": "How many reports were deleted.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    }
  },
  "required": [
    "deleted"
  ],
  "title": "CrashReportsCleared",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id?: one report (default: all). Returns {deleted}
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "diagnostics.crash_reports.clear",
  "label": "Delete Crash Reports",
  "panel": "",
  "params": "id?: one report (default: all). Returns {deleted}",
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
| [0.57.0](../../0.57.0/commands/diagnostics.crash_reports.clear.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/diagnostics.crash_reports.clear.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/diagnostics.crash_reports.clear.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/diagnostics.crash_reports.clear.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/diagnostics.crash_reports.clear.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/diagnostics.crash_reports.clear.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/diagnostics.crash_reports.clear.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/diagnostics.crash_reports.clear.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/diagnostics.crash_reports.clear.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/diagnostics.crash_reports.clear.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/diagnostics.crash_reports.clear.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
