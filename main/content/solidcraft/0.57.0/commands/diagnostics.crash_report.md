{
  "referenceBackend": "solidcraft",
  "referenceCategory": "diagnostics",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "diagnostics.crash_report",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/diagnostics.crash_report.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/diagnostics.crash_report.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/diagnostics.crash_report.json)

## Input JSON Schema

Read one crash report: the whole report as it was saved, with the paths of its files.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes | The report's id, as \`diagnostics.crash\_reports\` lists it. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read one crash report: the whole report as it was saved, with the paths of its files.",
  "properties": {
    "id": {
      "description": "The report's id, as `diagnostics.crash_reports` lists it.",
      "type": "string"
    }
  },
  "required": [
    "id"
  ],
  "title": "CrashReportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A crash report as saved, with where its files are. A report from an earlier release may lack some fields, and a report can carry more.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` app ` | ` not specified ` | No | The app's version, commit and build date. |  |
| ` backtrace ` | ` not specified ` | No | The stack, one frame \`symbol (file:line)\` each. |  |
| ` base ` | ` not specified ` | No | What the replay starts from. |  |
| ` command ` | ` not specified ` | No | The command running when it happened, with its parameters, if one was. |  |
| ` count ` | ` integer ` | No | How many times it happened. | minimum: ` 0 ` |
| ` design_path ` | ` string ` | No | Where the report's design is on this computer; only when it has one. |  |
| ` files ` | ` not specified ` | No | The files saved with the report, by what they are. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` first_seen ` | ` not specified ` | No | When it was first recorded (UTC). An unclean exit is recorded at a later launch. |  |
| ` id ` | ` string ` | No | The report's id. |  |
| ` kind ` | ` string ` | No | command\_panic, panic, kernel\_panic\_recovered or unclean\_exit. |  |
| ` last_seen ` | ` not specified ` | No | When it was last recorded (UTC). |  |
| ` location ` | ` not specified ` | No | Where in the code it happened. |  |
| ` message ` | ` not specified ` | No | The internal error's message. |  |
| ` minidump_path ` | ` string ` | No | Where the report's minidump is on this computer; only when it has one. |  |
| ` notes ` | ` not specified ` | No | What the report could not record, and why. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` path ` | ` string ` | No | The report's folder on this computer. |  |
| ` recent_commands ` | ` not specified ` | No | The commands run before it. |  |
| ` replay_path ` | ` string ` | No | Where the report's replay (\`solidcraft-cli run \<replay\_path\> --in \<design\_path\>\`) is on this computer; only when it has one. |  |
| ` reproduce ` | ` not specified ` | No | The command line that replays the crash, when it can be. |  |
| ` session ` | ` not specified ` | No | How long the app had been running. |  |
| ` signature ` | ` not specified ` | No | What tells this crash apart from others, so a repeat counts against the same report. |  |
| ` system ` | ` not specified ` | No | The operating system, architecture and graphics environment. |  |
| ` thread ` | ` not specified ` | No | The thread it happened on. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A crash report as saved, with where its files are. A report from an earlier release may lack some fields, and a report can carry more.",
  "properties": {
    "app": {
      "description": "The app's version, commit and build date."
    },
    "backtrace": {
      "description": "The stack, one frame `symbol (file:line)` each."
    },
    "base": {
      "description": "What the replay starts from."
    },
    "command": {
      "description": "The command running when it happened, with its parameters, if one was."
    },
    "count": {
      "description": "How many times it happened.",
      "minimum": 0,
      "type": "integer"
    },
    "design_path": {
      "description": "Where the report's design is on this computer; only when it has one.",
      "type": "string"
    },
    "files": {
      "description": "The files saved with the report, by what they are."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "first_seen": {
      "description": "When it was first recorded (UTC). An unclean exit is recorded at a later launch."
    },
    "id": {
      "description": "The report's id.",
      "type": "string"
    },
    "kind": {
      "description": "command_panic, panic, kernel_panic_recovered or unclean_exit.",
      "type": "string"
    },
    "last_seen": {
      "description": "When it was last recorded (UTC)."
    },
    "location": {
      "description": "Where in the code it happened."
    },
    "message": {
      "description": "The internal error's message."
    },
    "minidump_path": {
      "description": "Where the report's minidump is on this computer; only when it has one.",
      "type": "string"
    },
    "notes": {
      "description": "What the report could not record, and why."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The report's folder on this computer.",
      "type": "string"
    },
    "recent_commands": {
      "description": "The commands run before it."
    },
    "replay_path": {
      "description": "Where the report's replay (`solidcraft-cli run <replay_path> --in <design_path>`) is on this computer; only when it has one.",
      "type": "string"
    },
    "reproduce": {
      "description": "The command line that replays the crash, when it can be."
    },
    "session": {
      "description": "How long the app had been running."
    },
    "signature": {
      "description": "What tells this crash apart from others, so a repeat counts against the same report."
    },
    "system": {
      "description": "The operating system, architecture and graphics environment."
    },
    "thread": {
      "description": "The thread it happened on."
    }
  },
  "title": "CrashReport",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id: report id. The whole report: message, location, backtrace, app version and commit, system, the command that crashed and the recent ones, notes, and design_path / replay_path when the crash can be replayed (`solidcraft-cli run <replay_path> --in <design_path>`)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bug_report",
  "id": "diagnostics.crash_report",
  "label": "Crash Report",
  "panel": "",
  "params": "id: report id. The whole report: message, location, backtrace, app version and commit, system, the command that crashed and the recent ones, notes, and design_path / replay_path when the crash can be replayed (`solidcraft-cli run <replay_path> --in <design_path>`)",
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
| [0.61.0](../../0.61.0/commands/diagnostics.crash_report.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/diagnostics.crash_report.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/diagnostics.crash_report.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/diagnostics.crash_report.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/diagnostics.crash_report.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/diagnostics.crash_report.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/diagnostics.crash_report.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/diagnostics.crash_report.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/diagnostics.crash_report.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/diagnostics.crash_report.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/diagnostics.crash_report.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
