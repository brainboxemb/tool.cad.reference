{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "frame.member — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-frame.member.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/frame.member.md)

[Current command](../commands/frame.member.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/MemberName/description ` | ` "A name: text that isn't blank, at most 128 bytes once trimmed of the whitespace around it." ` | ` "A name: text that isn't blank, at most 128 characters once trimmed of the whitespace around it." ` |
| ` /$defs/MemberNames/description ` | ` "Names to keep, by line id. A name is text that isn't blank, at most 128 bytes once trimmed." ` | ` "Names to keep, by line id. A name is text that isn't blank, at most 128 characters once trimmed." ` |

Native metadata comparison only; runtime compatibility is not verified.
