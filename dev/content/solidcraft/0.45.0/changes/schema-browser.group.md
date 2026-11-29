{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "browser.group — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-browser.group.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/browser.group.md)

[Current command](../commands/browser.group.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/GroupName/description ` | ` "A name of at most 128 bytes once surrounding spaces are cut." ` | ` "A name of at most 128 characters once surrounding spaces are cut." ` |
| ` /properties/name/description ` | ` "The group's name, at most 128 bytes. Default: \"Group\" and the next number in the folder." ` | ` "The group's name, at most 128 characters. Default: \"Group\" and the next number in the folder." ` |

Native metadata comparison only; runtime compatibility is not verified.
