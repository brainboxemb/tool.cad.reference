{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "parts.library — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-parts.library.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/parts.library.md)

[Current command](../commands/parts.library.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/PartFamily/properties/threads ` | **Not present** | `` {"description": "For a family with a metric thread, the ways it can be made, as `thread` takes them\n(`cosmetic`, `modeled`); left out for the others.", "items": {"type": "string"}, "type": ["array", "null"]} `` |
| ` /properties/threads ` | **Not present** | `` {"description": "For a family with a metric thread, the ways it can be made, as `thread` takes them\n(`cosmetic`, `modeled`); left out for the others.", "items": {"type": "string"}, "type": ["array", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
