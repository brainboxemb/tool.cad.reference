{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.intersect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-sketch.intersect.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.intersect.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"refs: [{body}, {face: [x,y,z], body?}, {edge: [x,y,z], body?}, {sketch, curve}]: section curves (or points) with the sketch plane; projection_link?: bool (default true); construction?: bool (default the session's preference, off: the created curves are construction geometry); strict_occurrence_references?: bool (default false: keep ordinary links for ambiguous sketch sources and other placements of the receiving component; true requires a path for repeated sketch sources and refuses other placements of the receiving component or parts inside them). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

**0.79.0**

```json
"refs: [{body}, {face: [x,y,z], body?}, {edge: [x,y,z], body?}, {sketch, curve}, {plane}, {axis}]: section curves (or points) with the sketch plane (a plane gives the line where it crosses it; an axis is projected onto it, as sketch.project does); projection_link?: bool (default true); construction?: bool (default the session's preference, off: the created curves are construction geometry); strict_occurrence_references?: bool (default false: keep ordinary links for ambiguous sketch sources and other placements of the receiving component; true requires a path for repeated sketch sources and refuses other placements of the receiving component or parts inside them). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

Native metadata comparison only; runtime compatibility is not verified.
