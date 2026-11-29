{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "diagnostics.report_issue — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/registry-diagnostics.report_issue.html"
}

**Added** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Current command](../commands/diagnostics.report_issue.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bug_report",
  "id": "diagnostics.report_issue",
  "label": "Report an Issue",
  "panel": "",
  "params": "title: string; description?: string; type?: bug | feature | question; app?: slug (default solidcraft); system?, repro?, log?, screenshot?: bool (default true); design?, crash?: bool (default false). Files a problem report on tickets.solidcraft.io for the person: the app gathers what the report dialog would, sends it as a draft and opens it in their browser to review and file. Ask the person first. design and crash are never sent on an agent's word: asking for them shows the report dialog for the person to tick them. Returns {report, status, message?, url?, ticket?, dropped?}; follow it with diagnostics.report_issue_status. Needs the SolidCraft app (not headless)",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
