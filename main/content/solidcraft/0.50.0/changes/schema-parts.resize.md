{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "parts.resize — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-parts.resize.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/parts.resize.md)

[Current command](../commands/parts.resize.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/thread ` | **Not present** | `` {"default": null, "description": "`cosmetic` or `modeled`, as `parts.insert` takes it (left out: as the part has it).", "type": ["string", "null"]} `` |

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/thread ` | **Not present** | `` {"description": "How its thread is made now (`cosmetic` or `modeled`), for a part with a metric thread.", "type": ["string", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
