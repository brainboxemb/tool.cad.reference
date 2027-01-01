{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "construct.plane.midplane — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-construct.plane.midplane.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.plane.midplane.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"a, b: plane or planar face refs (halfway between; bisecting when they meet at an angle); other_bisector?: bool (planes that meet: halve the larger angle between them, not the smaller; default false); reverse?: bool (Reverse normal: the plane faces the other way, in the same place; default false); name?"
```

**0.79.0**

```json
"attachment?: as sketch.create (applied after reverse); a, b: plane or planar face refs (halfway between; bisecting when they meet at an angle); other_bisector?: bool (planes that meet: halve the larger angle between them, not the smaller; default false); reverse?: bool (Reverse normal: the plane faces the other way, in the same place; default false); name?"
```

Native metadata comparison only; runtime compatibility is not verified.
