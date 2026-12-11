{
  "referenceBackend": "solidcraft",
  "referenceCategory": "diagnostics",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "diagnostics.report_issue_status",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/diagnostics.report_issue_status.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/diagnostics.report_issue_status.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/diagnostics.report_issue_status.json)

## Input JSON Schema

Where a report from \`diagnostics.report\_issue\` is now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` report ` | ` string ` | Yes | The report's id, as \`diagnostics.report\_issue\` returned it. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Where a report from `diagnostics.report_issue` is now.",
  "properties": {
    "report": {
      "description": "The report's id, as `diagnostics.report_issue` returned it.",
      "type": "string"
    }
  },
  "required": [
    "report"
  ],
  "title": "ReportIssueStatusParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Where a report is.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` report ` | ` string ` | Yes | The report's id, for \`diagnostics.report\_issue\_status\`. |  |
| ` status ` | ` string ` | Yes | pending (the app is gathering it), awaiting\_user (the report dialog is open for the person to agree to the design or crash report), sending, opened (the draft is open in the person's browser to file), filed, queued (offline: it waits), failed. |  |
| ` dropped ` | ` array ` of (` string `) | No | Attachments asked for and not sent, and why. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` message ` | ` string \| null ` | No | What to tell the person. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` ticket ` | ` integer \| null ` | No | The ticket's number, once filed. | minimum: ` 0 `; format: ` "uint64" ` |
| ` url ` | ` string \| null ` | No | The draft's page (opened) or the ticket's (filed). |  |


### Structure: ` dropped `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Where a report is.",
  "properties": {
    "dropped": {
      "description": "Attachments asked for and not sent, and why.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "message": {
      "description": "What to tell the person.",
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
    "report": {
      "description": "The report's id, for `diagnostics.report_issue_status`.",
      "type": "string"
    },
    "status": {
      "description": "pending (the app is gathering it), awaiting_user (the report dialog is open for the person\nto agree to the design or crash report), sending, opened (the draft is open in the\nperson's browser to file), filed, queued (offline: it waits), failed.",
      "type": "string"
    },
    "ticket": {
      "description": "The ticket's number, once filed.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "url": {
      "description": "The draft's page (opened) or the ticket's (filed).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "report",
    "status"
  ],
  "title": "ReportIssueReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
report: id from diagnostics.report_issue. Returns {report, status, message?, url?, ticket?, dropped?}: status pending, awaiting_user (the report dialog waits for the person), sending, opened (in their browser to file), filed, queued (offline) or failed
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bug_report",
  "id": "diagnostics.report_issue_status",
  "label": "Report Status",
  "panel": "",
  "params": "report: id from diagnostics.report_issue. Returns {report, status, message?, url?, ticket?, dropped?}: status pending, awaiting_user (the report dialog waits for the person), sending, opened (in their browser to file), filed, queued (offline) or failed",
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
| [0.57.0](../../0.57.0/commands/diagnostics.report_issue_status.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/diagnostics.report_issue_status.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/diagnostics.report_issue_status.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/diagnostics.report_issue_status.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/diagnostics.report_issue_status.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/diagnostics.report_issue_status.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/diagnostics.report_issue_status.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/diagnostics.report_issue_status.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/diagnostics.report_issue_status.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/diagnostics.report_issue_status.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
