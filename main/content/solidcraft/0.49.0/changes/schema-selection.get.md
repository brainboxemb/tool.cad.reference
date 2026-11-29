{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "selection.get — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-selection.get.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/selection.get.md)

[Current command](../commands/selection.get.md)

## Output: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/all_bodies ` | **Not present** | `` {"description": "Every shown body is selected, by scope rather than by name: [`items`] names no bodies.\nLeft out when false, so an ordinary selection reads as it always did.", "type": "boolean"} `` |
| ` /properties/count/description ` | ` "How many items are selected." ` | `` "How many things are selected. A whole-body selection (see [`all_bodies`]) counts every\nshown body although [`items`] is empty." `` |

Native metadata comparison only; runtime compatibility is not verified.
