{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "timeline.rename_group — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-timeline.rename_group.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/timeline.rename_group.md)

[Current command](../commands/timeline.rename_group.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/NewName/description ` | ` "Text with something in it besides whitespace, at most 128 bytes long once the whitespace around it is trimmed (the bytes of its UTF-8, so fewer characters when some are not ASCII)." ` | ` "Text with something in it besides whitespace, at most 128 characters long once the whitespace around it is trimmed." ` |

Native metadata comparison only; runtime compatibility is not verified.
