{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.fillet — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.fillet.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.fillet.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.57.0**

```json
"Round one or several corners of a sketch with an arc of one radius, tangent to both curves.\nThe corner is two lines, or a line and an arc, or two arcs, that meet at a point. Two lines\nthat share no end are first brought to where they meet (the nearer end of a line that stops\nshort moves there, and a line that runs past is cut there, losing its shorter piece). With\nseveral corners the first arc carries the radius dimension and the rest are equal to it. A\ncorner that dimensions or constraints measure to stays as a virtual sharp corner on both\ncurves' extensions. An ellipse's axis line is never a side of a corner. One undo step."
```

**0.61.0**

```json
"Round one or several corners of a sketch with an arc of one radius, tangent to both curves.\nThe corner is two lines, or a line and an arc, or two arcs, that meet at a point. Two lines\nthat share no end are first brought to where they meet (the nearer end of a line that stops\nshort moves there, and a line that runs past is cut there, losing its shorter piece). Two\ncircles given as `a` and `b` that cross are cut there alike, each losing its shorter piece,\nand both crossings are rounded. With several corners the first arc carries the radius\ndimension and the rest are equal to it. A corner that dimensions or constraints measure to\nstays as a virtual sharp corner on both curves' extensions. An ellipse's axis line is never a\nside of a corner. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
