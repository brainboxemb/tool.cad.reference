{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.interference — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-inspect.interference.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.interference.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/PlacedUnchecked/properties/exact/description ` | `` "`false` when `distance_mm` was measured on the meshes; absent when measured on the exact\nfaces and edges or when `distance_mm` is absent." `` | `` "`false` when `distance_mm` was measured on the meshes, or where the search for the nearest\npoints ended while the gap was still closing; absent when measured on the exact faces and\nedges or when `distance_mm` is absent." `` |

Native metadata comparison only; runtime compatibility is not verified.
