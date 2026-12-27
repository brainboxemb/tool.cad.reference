{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "view.normal_to — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-view.normal_to.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.normal_to.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.73.0**

```json
"Look straight at the first selected planar face, plane or profile of a finished sketch, centred\non the point it was picked at (a plane: its origin; a profile: its centroid); asked again while\nalready facing it, look from the other side. Keeps the camera's distance, projection and up\naxis. Needs one of these in the selection. Display only: the design isn't changed and nothing\nis added to undo."
```

**0.74.0**

```json
"Look along a straight model edge or normal to a planar edge, planar face, plane or\nfinished sketch curve or profile. Uses the first supported selection. Targets the\npick on model geometry, the centre for circular edges and arcs, the origin for\nplanes and the centroid for profiles. Repeat to flip sides. Keeps the camera's\ndistance, projection and up axis without editing the design or adding undo history."
```

Native metadata comparison only; runtime compatibility is not verified.
