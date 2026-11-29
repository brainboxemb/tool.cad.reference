{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "file.insert_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-file.insert_step.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/file.insert_step.md)

[Current command](../commands/file.insert_step.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/link ` | **Not present** | ` {"description": "Keep a STEP source link for Update Links (default true). False keeps an independent\ncopy; without a disk path the web app keeps a copy.", "type": ["boolean", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
