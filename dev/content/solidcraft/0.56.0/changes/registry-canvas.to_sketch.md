{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "canvas.to_sketch — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-canvas.to_sketch.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/canvas.to_sketch.md)

[Current command](../commands/canvas.to_sketch.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"canvas?: id or name (default: the last canvas); name?: the new sketch's name. Traces the canvas image (dark drawing on a light background, or the reverse) into a new sketch on the canvas plane, lying exactly on the image: lines, splines and holes. at?: [x, y] a point on the canvas plane (mm), or a list of such points; given, only the region joined to each point whose colour is within tolerance of the colour there is traced, the regions of all the points together as one sketch; tolerance?: colour difference 0-100 (default 20), with at"
```

**0.56.0**

```json
"canvas?: id or name (default: the last canvas); name?: the new sketch's name. Traces the canvas image (dark drawing on a light background, or the reverse) into a new sketch on the canvas plane, lying exactly on the image: lines, splines and holes. at?: [x, y] a point on the canvas plane (mm), or a list of such points; given, only the region joined to each point whose colour is within tolerance of the colour there is traced, the regions of all the points together as one sketch; tolerance?: colour difference 0-100 (default 20), with at. regions?: [{at: [x, y], tolerance: 0-100}, ...] (1-64 regions) traces regions with independent tolerances; cannot be combined with at or tolerance"
```

Native metadata comparison only; runtime compatibility is not verified.
