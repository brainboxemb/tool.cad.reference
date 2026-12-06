{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "diagnostics.report_issue — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-diagnostics.report_issue.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/diagnostics.report_issue.md)

[Current command](../commands/diagnostics.report_issue.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/design/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/design/description `

**0.54.1**

```json
"Ask to attach the design file. Default: false. Only the person can agree to it, in the\nreport dialog."
```

**0.56.0**

```json
"Ask to attach the design file. Default: the person's saved choice (the report dialog's model\nbox as they left it). Only the person can agree to it: by that saved choice, or in the\nreport dialog, which asking for it opens when they have not."
```

Native metadata comparison only; runtime compatibility is not verified.
