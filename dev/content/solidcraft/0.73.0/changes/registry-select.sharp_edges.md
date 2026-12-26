{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "select.sharp_edges — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-select.sharp_edges.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/select.sharp_edges.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"angle_deg?: 1…179 (default 30), body?: solid body name (default: every shown solid body), add?: bool → selects the edges whose faces' normals turn by more than angle_deg, measured on the exact surfaces; tangent edges never"
```

**0.73.0**

```json
"angle_deg?: 1…179 (default 30), body?: solid body name (default: every shown solid body), add?: bool, convexity?: convex | concave | any (default any: convex takes the outward corners only, the edges to break or round, concave the inward ones; sharp edges that cannot be classified are in neither and come back as unclassified: [{body, edge}]) → selects the edges whose faces' normals turn by more than angle_deg, measured on the exact surfaces; tangent edges never"
```

Native metadata comparison only; runtime compatibility is not verified.
