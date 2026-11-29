{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "timeline.group — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-timeline.group.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/timeline.group.md)

[Current command](../commands/timeline.group.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/FolderName/description ` | ` "Text at most 128 bytes long once the whitespace around it is trimmed (the bytes of its UTF-8, so fewer characters when some are not ASCII). Blank text means the default name. Anything but text is read as no name." ` | ` "Text at most 128 characters long once the whitespace around it is trimmed. Blank text means the default name. Anything but text is read as no name." ` |

Native metadata comparison only; runtime compatibility is not verified.
