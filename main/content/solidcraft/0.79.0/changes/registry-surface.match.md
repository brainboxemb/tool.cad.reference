{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "surface.match — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-surface.match.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.match.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"body: surface name (the body whose face is rebuilt); faces?: [[x,y,z]] (points on that face, default: the body's first); target: body name (the body the seam must meet); edges: [[x,y,z]] (points on one edge chain of the target: the rebuilt boundary takes its place); order?: g1|g2|g3 (default g2: position and tangent plane, the curvature too, or how that curvature changes along the seam). The far boundary stays where it was, the face's holes, and notches cut into the two sides rebuilt between the ends, are cut again where they were (one that no longer fits is refused), so is a corner cut or notch at the far boundary (one that cannot be kept is left out, as before, and named in the reply's warning), and the body keeps its name"
```

**0.79.0**

```json
"body: surface name (the body whose face is rebuilt); faces?: [[x,y,z]] (points on that face, default: the body's first); target: body name (the body the seam must meet); edges: [[x,y,z]] (points on one edge chain of the target: the rebuilt boundary takes its place); order?: g1|g2|g3 (default g2: position and tangent plane, the curvature too, or how that curvature changes along the seam). The far boundary stays where it was, the face's holes, and notches cut into the two sides rebuilt between the ends, are cut again where they were (one that no longer fits is refused), so is a corner cut or notch at the far boundary (one that cannot be kept is left out, as before, and named in the reply's warning), the body's other faces stay as they are, joined to the rebuilt face wherever it still runs along the edge they shared (the reply's warning says where one no longer is, or where the rebuilt face crosses one; the rebuilt face faces as the target's surface does, and where that is against the sheet the faces joined to it are turned over with it, which the warning says: an Offset or a Thicken made on one of them goes to its other side; where the match closes the sheet, all its faces face outwards instead, the rebuilt one too, and a target turned over by surface.reverse_normal is not followed: where the rebuilt face so faces the other way than the target, the warning says it; a match saved before they were kept leaves the rebuilt face alone, also when it is edited, until an edit gives keep_other_faces: true), and the body keeps its name; keep_other_faces?: bool (default true; timeline.redefine without it keeps what the match has; false leaves the rebuilt face alone in the body, and of several faces on one surface rebuilds the first, not the picked one; with the others kept, a face whose curved far side one of them shares can have more control points, so giving true to a saved match can change the net an Edit Face was made on: that Edit Face then keeps its shape on the new net and its warning says so, or it is refused and asks to be edited again)"
```

Native metadata comparison only; runtime compatibility is not verified.
