{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "parts.hole_size — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-parts.hole_size.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/parts.hole_size.md)

## Registry fields

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.75.0**

```json
"family: as parts.library lists it; picks: [{type: face|edge, body, index, point}] on a hole's bore wall or rim (the first is answered) → diameter (mm), size? (the size parts.insert makes for that hole: the screw the hole is tapped for, else the largest that fits it), thread? (the thread the hole's own feature taps it with)"
```

**0.76.0**

```json
"family: as parts.library lists it; picks: [{type: face|edge, body, index, point}] on a hole's bore wall or rim (the first is answered) → diameter (mm), size? (the size parts.insert makes for that hole: the screw the hole is tapped for, or the bolt a clearance hole's feature was made for while the hole is ISO 273's for it, else the largest that fits it), thread? (the thread the hole's own feature taps it with)"
```

Native metadata comparison only; runtime compatibility is not verified.
