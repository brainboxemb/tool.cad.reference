{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "sheet.perforate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-sheet.perforate.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/sheet.perforate.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/body/description ` | ` "The sheet metal body. Default: the newest sheet." ` | ` "The sheet metal body. Default: the one sheet the outline lies on, else the only sheet there\nis. Needed where more than one fits." ` |

Native metadata comparison only; runtime compatibility is not verified.
