{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "view.normal_to — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/registry-view.normal_to.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.normal_to.md)

## Registry fields

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` disabled_reason ` | ` "select a planar face, a plane or a sketch profile" ` | ` "select a planar face, a cut face of a section, a plane, a straight or planar edge, or a finished sketch curve or profile" ` |
| ` params ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` params `

**0.73.0**

```json
"camera?: Camera (default: current session camera or home view) → camera; Look At the first selected planar face, plane or profile of a finished sketch, centered on the picked point (a profile: its centroid); repeat while aligned to flip the side; preserves scale and projection"
```

**0.74.0**

```json
"camera?: Camera (default: current session camera or home view) → camera; look along a straight edge or normal to a planar edge, flat face, cut face of a section, plane, finished sketch curve or profile; use the first supported pick and aim at the circle center for rims and arcs; repeat while aligned to flip the side; preserves scale and projection"
```

Native metadata comparison only; runtime compatibility is not verified.
