{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sheet.convert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sheet.convert.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sheet.convert.md)

[Current command](../commands/sheet.convert.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/keep_body ` | **Not present** | ` {"default": null, "description": "Keep the body as it was and make the sheet a new body beside it, so one body can be the\ntemplate for several sheets. Default: false (the body becomes the sheet).", "type": ["boolean", "null"]} ` |

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/note ` | **Not present** | ` {"description": "An informational message when a hole's start moved to the first face.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
