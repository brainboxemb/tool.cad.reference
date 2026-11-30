{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "surface.fillet — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-surface.fillet.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/surface.fillet.md)

[Current command](../commands/surface.fillet.md)

## Registry fields

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` disabled_reason ` | ` "not supported yet (issue #769)" ` | ` null ` |
| ` enabled ` | ` false ` | ` true ` |
| ` params ` | See value pair 3 | See value pair 3 |
| ` planned ` | ` "769" ` | **Not present** |

#### Value pair 3: ` params `

**0.50.0**

```json
"planned: a, b: {body, point} (two faces of separate bodies that meet or cross; the points pick the side the ball rolls on); radius: expr; trim?: both|first|none"
```

**0.52.0**

```json
"a, b: {body, point} (two surface bodies of one face each, a point [x,y,z] mm on each face; the points pick the side of the other surface that is kept: the side the rolling ball stays on; a point the round would cut away is refused); radius: expr (length > 0); trim?: both|first|none (default both: each surface is cut back to the round and sewn to it, one body under a's name, b's body gone; first: only a is cut back and sewn to the round, b is left as it was; none: neither changes and the round alone is a new surface body); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). The two surfaces must meet along one seam: more than one seam is refused. Each surface is cut where the other meets it, the kept pieces are sewn into a's body and the seam is rounded with an exact fillet. One undo step; nothing is made if the surfaces don't meet, or the ball does not fit"
```

Native metadata comparison only; runtime compatibility is not verified.
