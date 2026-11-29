{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "selection.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-selection.delete.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/selection.delete.md)

[Current command](../commands/selection.delete.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/all_bodies ` | **Not present** | `` {"default": null, "description": "Delete every shown body as well, by scope rather than by name: what Select All selected\n(`selection.get` reports it as `all_bodies`). Locked bodies stay. Default: false.", "type": ["boolean", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
