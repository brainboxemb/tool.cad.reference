{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "joint.origin — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-joint.origin.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.origin.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/circle/description ` | ` "The centre of a round end: a point on its wall or rim, the end's centre, or the round\nface's name." ` | ` "The centre of a round end: a point on its wall or rim, the end's centre, or the round\nface's name. The usual form for a hole, which it follows when the part changes." ` |
| ` /properties/edge/description ` | ` "A point on an edge of a planar face: the edge's middle, z out of the face, y into it." ` | `` "A point on an edge of a planar face: the edge's middle, z out of the face, y into it. On a\nround edge that is a point on the rim, not the centre: use `circle` for a hole." `` |
| ` /properties/point/description ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /properties/point/description `

**0.74.0**

```json
"A point: the frame's origin there, z along `z` (default: the world's z), x along `x`; or\nwith `sketch`, a sketch point id (e.g. `c1.center`, `p1`, `origin`)."
```

**0.75.0**

```json
"A point: the frame's origin there, z along `z` (default: the world's z), x along `x`. It is\nfixed in the part and does not follow a hole or a face that moves: use `circle` for a hole.\nOr with `sketch`, a sketch point id (e.g. `c1.center`, `p1`, `origin`), which follows the\nsketch."
```

Native metadata comparison only; runtime compatibility is not verified.
