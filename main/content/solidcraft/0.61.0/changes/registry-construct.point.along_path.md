{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "construct.point.along_path — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-construct.point.along_path.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Previous command](../../0.57.0/commands/construct.point.along_path.md)

[Current command](../commands/construct.point.along_path.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | ` "path: edge or sketch curve ref; t: expr, 0…1 along it (default 0.5); chain?: bool (an edge path runs along its whole tangent chain; default false); name?" ` | ` "path: edge or sketch curve ref; t: expr, 0…1 along it (default 0.5); chain?: bool (the path runs along its whole tangent chain, an edge's or a sketch curve's; default false); name?" ` |

Native metadata comparison only; runtime compatibility is not verified.
