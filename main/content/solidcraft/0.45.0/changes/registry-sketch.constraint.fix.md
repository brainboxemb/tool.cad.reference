{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.constraint.fix — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-sketch.constraint.fix.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.constraint.fix.md)

[Current command](../commands/sketch.constraint.fix.md)

## Registry fields

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.43.0**

```json
"entity: point or curve | entities: [points and curves]; fixed?: bool (default: fix them all unless all are fixed, then unfix); unfixing a point placed by parameter expressions (`sketch.inspect` shows them as its `fixed_by`) frees it where they come to now, as plain numbers"
```

**0.45.0**

```json
"entity: point or curve | entities: [points and curves] (3D points and drawn 3D curves too, not mixed with planar ones); fixed?: bool (default: fix them all unless all are fixed, then unfix); unfixing a point placed by parameter expressions (`sketch.inspect` shows them as its `fixed_by`) frees it where they come to now, as plain numbers"
```

Native metadata comparison only; runtime compatibility is not verified.
