{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "file.move — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-file.move.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/file.move.md)

[Current command](../commands/file.move.md)

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/warnings ` | **Not present** | ` {"description": "Set when the check for link cycles reached its limit before it finished: the file is\nfiled, and no cycle was found in the links checked.", "items": {"type": "string"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
