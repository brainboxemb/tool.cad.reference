{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "model.edges — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-model.edges.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/model.edges.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | ` "body: name" ` | ` "body: name, at?: feature id\|name (the body as it was right after that feature, without moving the history marker; not past the marker)" ` |

Native metadata comparison only; runtime compatibility is not verified.
