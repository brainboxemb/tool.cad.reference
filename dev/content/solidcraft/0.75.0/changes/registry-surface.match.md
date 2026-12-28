{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "surface.match — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-surface.match.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.match.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"body: surface name (the body whose face is rebuilt); faces?: [[x,y,z]] (points on that face, default: the body's first); target: body name (the body the seam must meet); edges: [[x,y,z]] (points on one edge chain of the target: the rebuilt boundary takes its place); order?: g1|g2|g3 (default g2: position and tangent plane, the curvature too, or how that curvature changes along the seam). The far boundary stays where it was, the face's holes, and notches cut into the two sides rebuilt between the ends, are cut again where they were (one that no longer fits is refused), and the body keeps its name"
```

**0.75.0**

```json
"body: surface name (the body whose face is rebuilt); faces?: [[x,y,z]] (points on that face, default: the body's first); target: body name (the body the seam must meet); edges: [[x,y,z]] (points on one edge chain of the target: the rebuilt boundary takes its place); order?: g1|g2|g3 (default g2: position and tangent plane, the curvature too, or how that curvature changes along the seam). The far boundary stays where it was, the face's holes, and notches cut into the two sides rebuilt between the ends, are cut again where they were (one that no longer fits is refused), so is a corner cut or notch at the far boundary (one that cannot be kept is left out, as before, and named in the reply's warning), and the body keeps its name"
```

Native metadata comparison only; runtime compatibility is not verified.
