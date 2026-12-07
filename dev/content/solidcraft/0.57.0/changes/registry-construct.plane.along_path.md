{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "construct.plane.along_path — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-construct.plane.along_path.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/construct.plane.along_path.md)

[Current command](../commands/construct.plane.along_path.md)

## Registry fields

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` state ` | **Not present** | ` {"checked": null, "pressed": false} ` |

#### Value pair 1: ` params `

**0.56.0**

```json
"path: edge or sketch curve ref; t: expr, 0…1 along it (default 0.5); name? The plane is square to the path there"
```

**0.57.0**

```json
"path: edge or sketch curve ref; t: expr, 0…1 along it (default 0.5); chain?: bool (an edge path runs along its whole tangent chain; default false); orientation?: \"across\" | \"along\" (across, the default, is square to the path there; along holds the path's tangent, square to the path's own plane, against an upright wall beside a body's edge); name?"
```

Native metadata comparison only; runtime compatibility is not verified.
