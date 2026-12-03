{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "surface.stitch — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-surface.stitch.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/surface.stitch.md)

[Current command](../commands/surface.stitch.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /description ` | ` "Sew surface bodies into the first one along the edges they share; a solid when they close. One\nundo step." ` | `` "Sew surface bodies into the first one along the edges they share; a solid when they close.\nKeeps the first body's name unless `body_name` is given. One undo step." `` |

Native metadata comparison only; runtime compatibility is not verified.
