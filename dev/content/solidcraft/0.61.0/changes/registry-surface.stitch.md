{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "surface.stitch — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-surface.stitch.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.stitch.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | ` "bodies: [names] (surfaces sewn into the first; a solid when they close); tolerance?: expr (default: tight); name?, body_name?" ` | ` "bodies: [names] (surfaces sewn into the first; a solid when they close); tolerance?: expr (default: tight); allow_open?: bool (default false; suppress the open-boundary warning for an intentionally open sheet); name?, body_name?" ` |

Native metadata comparison only; runtime compatibility is not verified.
