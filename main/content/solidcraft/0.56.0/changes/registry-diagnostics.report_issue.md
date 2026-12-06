{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "diagnostics.report_issue — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-diagnostics.report_issue.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/diagnostics.report_issue.md)

[Current command](../commands/diagnostics.report_issue.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"title: string; description?: string; type?: bug | feature | question; app?: slug (default solidcraft); system?, repro?, log?, screenshot?: bool (default true); design?, crash?: bool (default false). Files a problem report on tickets.solidcraft.io for the person: the app gathers what the report dialog would, sends it as a draft and opens it in their browser to review and file. Ask the person first. design and crash are never sent on an agent's word: asking for them shows the report dialog for the person to tick them. Returns {report, status, message?, url?, ticket?, dropped?}; follow it with diagnostics.report_issue_status. Needs the SolidCraft app (not headless)"
```

**0.56.0**

```json
"title: string; description?: string; type?: bug | feature | question; app?: slug (default solidcraft); system?, repro?, log?, screenshot?: bool (default true); design?, crash?: bool (default false). Files a problem report on tickets.solidcraft.io for the person: the app gathers what the report dialog would, sends it as a draft and opens it in their browser to review and file. Ask the person first. design and crash are never sent on an agent's word: the design goes when the person left the report dialog's model box ticked (their saved choice; design omitted follows it, design: false leaves it out); otherwise asking for it, or for crash, shows the report dialog for the person to tick them. Returns {report, status, message?, url?, ticket?, dropped?}; follow it with diagnostics.report_issue_status. Needs the SolidCraft app (not headless)"
```

Native metadata comparison only; runtime compatibility is not verified.
