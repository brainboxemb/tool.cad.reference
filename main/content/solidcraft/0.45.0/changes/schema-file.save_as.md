{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "file.save_as — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-file.save_as.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/file.save_as.md)

[Current command](../commands/file.save_as.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/cache_not_saved ` | **Not present** | ` {"description": "A requested model cache was omitted and the next open will rebuild the design (#18815).\nAbsent when the cache was included, disabled, or the format does not support it.", "type": ["string", "null"]} ` |
| ` /properties/warnings/description ` | ` "A newer file: what could not be kept, in sentences, when something could not." ` | ` "Save notices shown in the desktop app, including an omitted model cache." ` |

Native metadata comparison only; runtime compatibility is not verified.
