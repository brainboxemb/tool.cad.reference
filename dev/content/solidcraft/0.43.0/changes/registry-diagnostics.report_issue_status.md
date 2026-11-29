{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "diagnostics.report_issue_status — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/registry-diagnostics.report_issue_status.html"
}

**Added** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Current command](../commands/diagnostics.report_issue_status.md)

## Native metadata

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
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
