{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "file.save_as — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-file.save_as.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.save_as.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/link_warning ` | **Not present** | `` {"description": "Saving to a new file: the component link check stopped at a link graph limit, as opening\nthe file will say. Also the last of `warnings`.", "type": ["string", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
