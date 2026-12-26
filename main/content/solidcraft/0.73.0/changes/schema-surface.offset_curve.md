{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.offset_curve — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-surface.offset_curve.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.offset_curve.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/face/description ` | See value pair 1 | See value pair 1 |
| ` /properties/flip ` | **Not present** | ` {"default": null, "description": "From a curve lying on the face: offset to the other side of it than the face point.\nDefault: false. Refused from an edge, whose offset always goes into the face.", "type": ["boolean", "null"]} ` |
| ` /properties/link ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /properties/face/description `

**0.61.0**

```json
"A point [x, y, z] in mm on the face: it picks the face (the body's face nearest it). From a\nsketch curve it also picks the side: the offset goes toward the side of the curve that the\npoint is on, and a point on the curve itself is refused. From an edge the point does not pick\nthe side: the offset always goes into the face."
```

**0.73.0**

```json
"A point [x, y, z] in mm on the face: it picks the face (the body's face nearest it). From a\nsketch curve it also picks the side: the offset goes toward the side of the curve that the\npoint is on, and a point on the curve itself is refused. The offset stays on that side when\nthe curve moves past the point later. From an edge the point does not pick the side: the\noffset always goes into the face."
```

#### Value pair 3: ` /properties/link `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "The id of an offset curve's link in the active sketch: change that offset curve to these\nvalues (one undo step; the link and its 3D curves keep their ids) instead of adding one.\nWith the same `face` point and the same sketch curve it also stays on the side it is on.",
  "type": [
    "string",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
