{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "route.create — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-route.create.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.create.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true}…] (2…64, in order along the route, as `route.check` takes them); name? (default: Route and the first number no route has); od?: the cable's outside diameter (mm, above 0) → route (its id), name, anchors. Each anchor is resolved to the part as shown and kept in that part's local coordinates. A component name must select one placement. If an occurrence has several parent placements, give the full occurrence path. A rounded corner needs its own `radius`. A part under a linked source also keeps the source's fingerprint, so a re-sourced link breaks the anchor instead of silently moving the point. One undo step"
```

**0.61.0**

```json
"anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true}…] (2…64, in order along the route, as `route.check` takes them); name? (default: Route and the first number no route has); od?: the cable's outside diameter (mm, above 0) → route (its id), name, anchors. Each anchor is resolved to the part as shown and kept in that part's local coordinates. A component name must select one placement. If an occurrence has several parent placements, give the full occurrence path. A rounded corner needs its own `radius`. A part under a linked source also keeps the source's fingerprint, so a re-sourced link breaks the anchor instead of silently moving the point. A cable of a set length:      lengths?: [mm, one a span] or cut_length?: mm (shared out over the spans as laid at the pose shown), with each anchor's      direction?: [x,y,z] (the cable's world direction there, which turns with the part) and slides?: true (a ring or guide,      not a tie; corners only); `route.check` then solves the shape the cable takes. A route with lengths passes through every      anchor: `round` is refused with them. One undo step"
```

Native metadata comparison only; runtime compatibility is not verified.
