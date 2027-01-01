{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "construct.plane.square_to_line — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-construct.plane.square_to_line.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.plane.square_to_line.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"line: straight edge, sketch line or axis ref; point: vertex, sketch point, construction point or fixed point; reverse?: bool (Reverse normal: the plane faces the other way, in the same place; default false); name? The plane passes through the point and is square to the line"
```

**0.79.0**

```json
"attachment?: as sketch.create (applied after reverse); line: straight edge, sketch line or axis ref; point: vertex, sketch point, construction point or fixed point; reverse?: bool (Reverse normal: the plane faces the other way, in the same place; default false); name? The plane passes through the point and is square to the line"
```

Native metadata comparison only; runtime compatibility is not verified.
