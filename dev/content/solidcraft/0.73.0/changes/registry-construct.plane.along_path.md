{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "construct.plane.along_path — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-construct.plane.along_path.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.plane.along_path.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Construct", "in_menu": true, "label": "Plane Along Path", "tab": "Model"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"path: edge or sketch curve ref; t: expr, 0…1 along it (default 0.5); chain?: bool (the path runs along its whole tangent chain, an edge's or a sketch curve's; default false); orientation?: \"across\" | \"along\" (across, the default, is square to the path there; along holds the path's tangent, square to the path's own plane, against an upright wall beside a body's edge); name?"
```

**0.73.0**

```json
"path: edge or sketch curve ref; t: expr, 0…1 along it (default 0.5); chain?: bool (the path runs along its whole tangent chain, an edge's or a sketch curve's; default false); orientation?: \"across\" | \"along\" (across, the default, is square to the path there; along holds the path's tangent, square to the path's own plane, against an upright wall beside a body's edge); reverse?: bool (Reverse normal: the plane faces the other way, in the same place; default false); name?"
```

Native metadata comparison only; runtime compatibility is not verified.
