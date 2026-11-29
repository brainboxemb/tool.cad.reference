{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "diagnostics.report_issue — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-diagnostics.report_issue.html"
}

**Added** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Current command](../commands/diagnostics.report_issue.md)

## Native metadata

```json
{
  "input": {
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
        "description": "Ask to attach the design file. Default: false. Only the person can agree to it, in the\nreport dialog.",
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
  },
  "output": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
