{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "construct.plane.square_to_line — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-construct.plane.square_to_line.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.plane.square_to_line.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Construct", "in_menu": true, "label": "Plane Through Point, Square To Line", "tab": "Model"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"line: straight edge, sketch line or axis ref; point: vertex, sketch point, construction point or fixed point; name? The plane passes through the point and is square to the line"
```

**0.73.0**

```json
"line: straight edge, sketch line or axis ref; point: vertex, sketch point, construction point or fixed point; reverse?: bool (Reverse normal: the plane faces the other way, in the same place; default false); name? The plane passes through the point and is square to the line"
```

Native metadata comparison only; runtime compatibility is not verified.
