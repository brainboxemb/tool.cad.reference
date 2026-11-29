{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "diagnostics.report_issue_status — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-diagnostics.report_issue_status.html"
}

**Added** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Current command](../commands/diagnostics.report_issue_status.md)

## Native metadata

```json
{
  "input": {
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
