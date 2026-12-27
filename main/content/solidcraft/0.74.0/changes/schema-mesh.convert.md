{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "mesh.convert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-mesh.convert.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/mesh.convert.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /properties/repair/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/repair/description `

**0.73.0**

```json
"Repair the mesh first, without moving it: corners a hair apart made one, doubled facets and\nfins taken out, faces that meet part way along an edge split there, edges of more than two\ntriangles left with two, every sheet turned outward, holes filled over their own corners,\nloose debris taken out. A mesh the repair cannot close is refused, with the edges left. By\nthe standard method, a repaired mesh refused for open edges gives way to the mesh as given.\nDefault: false, the mesh as it is."
```

**0.74.0**

```json
"Repair the mesh first, without moving it: corners a hair apart made one, doubled facets and\nfins taken out, faces that meet part way along an edge split there, edges of more than two\ntriangles left with two, every sheet turned outward, holes filled over their own corners,\nloose debris taken out. A mesh the repair cannot close is refused, with the edges left. By\nthe standard method, a repaired mesh refused for open edges gives way to the mesh as\ngiven, and the feature says so. Default: false, the mesh as it is."
```

Native metadata comparison only; runtime compatibility is not verified.
