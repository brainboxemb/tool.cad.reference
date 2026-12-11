{
  "referenceBackend": "solidcraft",
  "referenceCategory": "diagnostics",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "diagnostics.report_issue",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/diagnostics.report_issue.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/diagnostics.report_issue.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/diagnostics.report_issue.json)

## Input JSON Schema

File a problem report on tickets.solidcraft.io for the person using SolidCraft, as the report dialog would: the app gathers system info, the failed operation, the log and a screenshot, sends them as a draft and opens it in the person's browser to review and file. Ask the person first. Their design and crash dumps are never sent on an agent's word: asking for them shows the report dialog for the person to tick them.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` title ` | ` string ` | Yes | A short title for the problem. |  |
| ` app ` | ` string \| null ` | No | The app the ticket is for, by slug. Default: solidcraft. | default: ` null ` |
| ` crash ` | ` boolean \| null ` | No | Ask to attach the latest crash report. Default: false. Only the person can agree to it. | default: ` null ` |
| ` description ` | ` string \| null ` | No | What happened and what was expected (Markdown). | default: ` null ` |
| ` design ` | ` boolean \| null ` | No | Ask to attach the design file. Default: the person's saved choice (the report dialog's model box as they left it). Only the person can agree to it: by that saved choice, or in the report dialog, which asking for it opens when they have not. | default: ` null ` |
| ` log ` | ` boolean \| null ` | No | Attach the last lines of the log. Default: true. | default: ` null ` |
| ` repro ` | ` boolean \| null ` | No | Attach the failed operation's details (the command, its parameters and error). Default: true. | default: ` null ` |
| ` screenshot ` | ` boolean \| null ` | No | Attach a screenshot of the window. Default: true. | default: ` null ` |
| ` system ` | ` boolean \| null ` | No | Attach system info (version, commit, OS, GPU). Default: true. | default: ` null ` |
| ` type ` | [` ReportKind `](#input-json-schema-type-reportkind) \| ` null ` | No | bug (default), feature or question. | default: ` null ` |


### Structure: ` type `

- ` anyOf 1 ` — [` ReportKind `](#input-json-schema-type-reportkind)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ReportKind

` string `

The kind of ticket. enum: ` ["bug", "feature", "question"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ReportKind": {
      "description": "The kind of ticket.",
      "enum": [
        "bug",
        "feature",
        "question"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "File a problem report on tickets.solidcraft.io for the person using SolidCraft, as the report\ndialog would: the app gathers system info, the failed operation, the log and a screenshot,\nsends them as a draft and opens it in the person's browser to review and file. Ask the person\nfirst. Their design and crash dumps are never sent on an agent's word: asking for them shows\nthe report dialog for the person to tick them.",
  "properties": {
    "app": {
      "default": null,
      "description": "The app the ticket is for, by slug. Default: solidcraft.",
      "type": [
        "string",
        "null"
      ]
    },
    "crash": {
      "default": null,
      "description": "Ask to attach the latest crash report. Default: false. Only the person can agree to it.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "description": {
      "default": null,
      "description": "What happened and what was expected (Markdown).",
      "type": [
        "string",
        "null"
      ]
    },
    "design": {
      "default": null,
      "description": "Ask to attach the design file. Default: the person's saved choice (the report dialog's model\nbox as they left it). Only the person can agree to it: by that saved choice, or in the\nreport dialog, which asking for it opens when they have not.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "log": {
      "default": null,
      "description": "Attach the last lines of the log. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "repro": {
      "default": null,
      "description": "Attach the failed operation's details (the command, its parameters and error). Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "screenshot": {
      "default": null,
      "description": "Attach a screenshot of the window. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "system": {
      "default": null,
      "description": "Attach system info (version, commit, OS, GPU). Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "title": {
      "description": "A short title for the problem.",
      "type": "string"
    },
    "type": {
      "anyOf": [
        {
          "$ref": "#/$defs/ReportKind"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "bug (default), feature or question."
    }
  },
  "required": [
    "title"
  ],
  "title": "ReportIssueParams",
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
title: string; description?: string; type?: bug | feature | question; app?: slug (default solidcraft); system?, repro?, log?, screenshot?: bool (default true); design?, crash?: bool (default false). Files a problem report on tickets.solidcraft.io for the person: the app gathers what the report dialog would, sends it as a draft and opens it in their browser to review and file. Ask the person first. design and crash are never sent on an agent's word: the design goes when the person left the report dialog's model box ticked (their saved choice; design omitted follows it, design: false leaves it out); otherwise asking for it, or for crash, shows the report dialog for the person to tick them. Returns {report, status, message?, url?, ticket?, dropped?}; follow it with diagnostics.report_issue_status. Needs the SolidCraft app (not headless)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bug_report",
  "id": "diagnostics.report_issue",
  "label": "Report an Issue",
  "panel": "",
  "params": "title: string; description?: string; type?: bug | feature | question; app?: slug (default solidcraft); system?, repro?, log?, screenshot?: bool (default true); design?, crash?: bool (default false). Files a problem report on tickets.solidcraft.io for the person: the app gathers what the report dialog would, sends it as a draft and opens it in their browser to review and file. Ask the person first. design and crash are never sent on an agent's word: the design goes when the person left the report dialog's model box ticked (their saved choice; design omitted follows it, design: false leaves it out); otherwise asking for it, or for crash, shows the report dialog for the person to tick them. Returns {report, status, message?, url?, ticket?, dropped?}; follow it with diagnostics.report_issue_status. Needs the SolidCraft app (not headless)",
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
| [0.57.0](../../0.57.0/commands/diagnostics.report_issue.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/diagnostics.report_issue.md) | metadata changed | input: modified |
| [0.54.1](../../0.54.1/commands/diagnostics.report_issue.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/diagnostics.report_issue.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/diagnostics.report_issue.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/diagnostics.report_issue.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/diagnostics.report_issue.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/diagnostics.report_issue.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/diagnostics.report_issue.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/diagnostics.report_issue.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
