{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "sketch.slot.arc_center — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/registry-sketch.slot.arc_center.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/sketch.slot.arc_center.md)

[Current command](../commands/sketch.slot.arc_center.md)

## Registry fields

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.42.0**

```json
"center, start: centre arc start, end: direction of the centre arc end (counter-clockwise) or sweep: degrees (0 < sweep < 360), width; returns centre_arc and middle. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

**0.43.0**

```json
"center, start: centre arc start, end: direction of the centre arc end (counter-clockwise) or sweep: degrees (0 < sweep < 360), width: number or expression (an expression naming a parameter is a dimension driven by it); returns centre_arc and middle. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

Native metadata comparison only; runtime compatibility is not verified.
