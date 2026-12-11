{
  "referenceBackend": "solidcraft",
  "referenceCategory": "diagnostics",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "diagnostics.crash_reports",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/diagnostics.crash_reports.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/diagnostics.crash_reports.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/diagnostics.crash_reports.json)

## Input JSON Schema

List this computer's crash reports, newest first. They stay on this computer and are never sent anywhere. Read one with \`diagnostics.crash\_report\`; reproduce one with \`solidcraft-cli crashes replay \<id\>\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` limit ` | ` integer \| null ` | No | How many reports to list, newest first. Default: 20; at most 1000 are listed, whatever the limit. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List this computer's crash reports, newest first. They stay on this computer and are never\nsent anywhere. Read one with `diagnostics.crash_report`; reproduce one with\n`solidcraft-cli crashes replay <id>`.",
  "properties": {
    "limit": {
      "default": null,
      "description": "How many reports to list, newest first. Default: 20; at most 1000 are listed, whatever\nthe limit.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "CrashReportsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`diagnostics.crash\_reports\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dir ` | ` string ` | Yes | The crash report folder on this computer. |  |
| ` reports ` | ` array ` of ([` Summary `](#output-json-schema-type-summary)) | Yes | The reports, newest first. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` reports `

- ` Array item ` — [` Summary `](#output-json-schema-type-summary)

### Referenced types

#### Output JSON Schema type Summary

` object `

One report, as listed (and as \`diagnostics.crash\_reports\` describes it, #10909).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string \| null ` | Yes | The command running when it happened, if one was. |  |
| ` count ` | ` integer ` | Yes | Times it happened. | minimum: ` 0 `; format: ` "uint64" ` |
| ` graphics_failure ` | ` boolean ` | Yes | The graphics failed (\[\`graphics\_failure\`\]): the device was lost, the run died in a graphics startup step, or the native crash was in a graphics driver. | default: ` false ` |
| ` id ` | ` string ` | Yes | The report's id, which \`diagnostics.crash\_report\` reads. |  |
| ` kind ` | ` string ` | Yes | \`command\_panic\`, \`panic\`, \`kernel\_panic\_recovered\`, \`unclean\_exit\`, \`device\_lost\` or \`device\_lost\_recovered\`. |  |
| ` message ` | ` string ` | Yes | The internal error's message. |  |
| ` path ` | ` string ` | Yes | The report's folder. |  |
| ` replayable ` | ` boolean ` | Yes | \`replay.json\` and the design (\`design.sc\`) are there: the crash can be replayed. |  |
| ` time ` | ` string ` | Yes | When the report was first recorded (UTC). Unclean exits are recorded at a later launch, which may be days after the session ended, rather than at the exact exit time. |  |
| ` version ` | ` string ` | Yes | The version of SolidCraft it happened in. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` renderer ` | ` string \| null ` | No | The renderer of the run that crashed, as it recorded it (\[\`set\_environment\`\]), if it did. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Summary": {
      "description": "One report, as listed (and as `diagnostics.crash_reports` describes it, #10909).",
      "properties": {
        "command": {
          "description": "The command running when it happened, if one was.",
          "type": [
            "string",
            "null"
          ]
        },
        "count": {
          "description": "Times it happened.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "graphics_failure": {
          "default": false,
          "description": "The graphics failed ([`graphics_failure`]): the device was lost, the run died in a graphics\nstartup step, or the native crash was in a graphics driver.",
          "type": "boolean"
        },
        "id": {
          "description": "The report's id, which `diagnostics.crash_report` reads.",
          "type": "string"
        },
        "kind": {
          "description": "`command_panic`, `panic`, `kernel_panic_recovered`, `unclean_exit`, `device_lost` or\n`device_lost_recovered`.",
          "type": "string"
        },
        "message": {
          "description": "The internal error's message.",
          "type": "string"
        },
        "path": {
          "description": "The report's folder.",
          "type": "string"
        },
        "renderer": {
          "description": "The renderer of the run that crashed, as it recorded it ([`set_environment`]), if it did.",
          "type": [
            "string",
            "null"
          ]
        },
        "replayable": {
          "description": "`replay.json` and the design (`design.sc`) are there: the crash can be replayed.",
          "type": "boolean"
        },
        "time": {
          "description": "When the report was first recorded (UTC). Unclean exits are recorded at a later launch,\nwhich may be days after the session ended, rather than at the exact exit time.",
          "type": "string"
        },
        "version": {
          "description": "The version of SolidCraft it happened in.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "kind",
        "time",
        "message",
        "command",
        "count",
        "version",
        "path",
        "replayable",
        "graphics_failure"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `diagnostics.crash_reports` returns.",
  "properties": {
    "dir": {
      "description": "The crash report folder on this computer.",
      "type": "string"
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
    "reports": {
      "description": "The reports, newest first.",
      "items": {
        "$ref": "#/$defs/Summary"
      },
      "type": "array"
    }
  },
  "required": [
    "dir",
    "reports"
  ],
  "title": "CrashReportList",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
limit?: number (default 20). Lists this computer's crash reports, newest first: {dir, reports: [{id, kind, time, message, command, count, version, path, replayable}]}. kind: command_panic | panic | kernel_panic_recovered | unclean_exit | device_lost | device_lost_recovered (a lost graphics device replaced in the same session, with its renderer). Read one with diagnostics.crash_report; reproduce it with `solidcraft-cli crashes replay <id>`
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bug_report",
  "id": "diagnostics.crash_reports",
  "label": "Crash Reports",
  "panel": "",
  "params": "limit?: number (default 20). Lists this computer's crash reports, newest first: {dir, reports: [{id, kind, time, message, command, count, version, path, replayable}]}. kind: command_panic | panic | kernel_panic_recovered | unclean_exit | device_lost | device_lost_recovered (a lost graphics device replaced in the same session, with its renderer). Read one with diagnostics.crash_report; reproduce it with `solidcraft-cli crashes replay <id>`",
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
| [0.61.0](../../0.61.0/commands/diagnostics.crash_reports.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/diagnostics.crash_reports.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/diagnostics.crash_reports.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/diagnostics.crash_reports.md) | metadata changed | output: modified |
| [0.52.0](../../0.52.0/commands/diagnostics.crash_reports.md) | unchanged | output: modified |
| [0.50.0](../../0.50.0/commands/diagnostics.crash_reports.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/diagnostics.crash_reports.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/diagnostics.crash_reports.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/diagnostics.crash_reports.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/diagnostics.crash_reports.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/diagnostics.crash_reports.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
