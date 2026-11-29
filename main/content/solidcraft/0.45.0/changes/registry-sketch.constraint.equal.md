{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.constraint.equal — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-sketch.constraint.equal.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.constraint.equal.md)

[Current command](../commands/sketch.constraint.equal.md)

## Registry fields

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.43.0**

```json
"a, b: lines or circles/arcs; or curves: [2 to 200 lines or circles/arcs], each made equal to the first, in one step; any of them may be a model edge {edge: [x,y,z], body?} or vertex {vertex: [x,y,z], body?}, projected into the sketch first (reported in created)"
```

**0.45.0**

```json
"a, b: lines or circles/arcs (in a 3D sketch, two drawn 3D lines or two drawn 3D arcs); or curves: [2 to 200 lines or circles/arcs], each made equal to the first, in one step; any of them may be a model edge {edge: [x,y,z], body?} or vertex {vertex: [x,y,z], body?}, projected into the sketch first (reported in created)"
```

Native metadata comparison only; runtime compatibility is not verified.
