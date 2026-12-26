{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.drag — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.drag.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.drag.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Drag a sketch point or curve from where it was grabbed to a position: points and the\nmaterial point grabbed on a line move toward it within the design constraints, and when exact\nplacement is impossible, bounded feasible steps minimize the cursor distance. Splines slide\nby `to` minus `from`; a circle or arc grabbed on its edge takes the radius to `to`. Long\nmoves keep the solution branch, and arcs cannot sweep through their starts. With\n`live: true` (one frame of a drag; such calls are not checked against this schema yet), later\nfeatures stay stale until `sketch.drag_end`, and `dof` stays from before the drag."
```

**0.73.0**

```json
"Drag a sketch point or curve from where it was grabbed to a position: points and the\nmaterial point grabbed on a line move toward it within the design constraints, and when exact\nplacement is impossible, bounded feasible steps minimize the cursor distance. Splines slide\nby `to` minus `from`; a circle or arc grabbed on its edge takes the radius to `to`, or moves by `to` minus `from`\nwhen the constraints hold its radius. Long\nmoves keep the solution branch, and arcs cannot sweep through their starts. With\n`live: true` (one frame of a drag; such calls are not checked against this schema yet), later\nfeatures stay stale until `sketch.drag_end`, and `dof` stays from before the drag."
```

Native metadata comparison only; runtime compatibility is not verified.
