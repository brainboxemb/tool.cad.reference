{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "component.metadata — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-component.metadata.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/component.metadata.md)

[Current command](../commands/component.metadata.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/finish ` | **Not present** | ` {"description": "Its finish, free text (\"powder coat, RAL 9005, matt\"), or null when it has none. The\ndesign's own too.", "type": ["string", "null"]} ` |
| ` /properties/material/description ` | ` "Its static material (what its bill of materials rows say it is made of), or null when it\nhas none. Not given for the design." ` | ` "Its static material (what its bill of materials rows say it is made of), or null when it\nhas none. The design's own too: a single part holds its material itself." ` |

Native metadata comparison only; runtime compatibility is not verified.
