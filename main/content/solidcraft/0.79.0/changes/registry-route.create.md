{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "route.create — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-route.create.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.create.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true}…] (2…64, in order along the route, as `route.check` takes them); name? (default: Route and the first number no route has); od?: the cable's outside diameter (mm, above 0) → route (its id), name, anchors. Each anchor is resolved to the part as shown and kept in that part's local coordinates. A component name must select one placement. If an occurrence has several parent placements, give the full occurrence path. A rounded corner needs its own `radius`. A part under a linked source also keeps the source's fingerprint, so a re-sourced link breaks the anchor instead of silently moving the point. A cable of a set length: lengths?: [mm, one a span] or cut_length?: mm (shared out over the spans as laid at the pose shown), with each anchor's direction?: [x,y,z] (the cable's world direction there, which turns with the part) and slides?: true (a ring or guide, not a tie; corners only); `route.check` then solves the shape the cable takes. A route with lengths passes through every anchor: `round` is refused with them. A flat cable (ribbon): section?: {kind: ribbon, width, thickness} (mm; no `od`, no lengths), with each anchor's normal?: [x,y,z] (the ribbon's face normal there, world, turning with the part): its face is held at those anchors and along each rounded corner (flat around the bend without a normal), and twists evenly between them. One undo step"
```

**0.79.0**

```json
"anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true}…] (2…64, in order along the route, as `route.check` takes them); name? (default: Route and the first number no route has); od?: the cable's outside diameter (mm, above 0) → route (its id), name, anchors. Each anchor is resolved to the part as shown and kept in that part's local coordinates. A component name must select one placement. If an occurrence has several parent placements, give the full occurrence path. A rounded corner needs its own `radius`. A part under a linked source also keeps the source's fingerprint, so a re-sourced link breaks the anchor instead of silently moving the point. A cable of a set length: lengths?: [mm, one a span] or cut_length?: mm (shared out over the spans as laid at the pose shown), with each anchor's direction?: [x,y,z] (the cable's world direction there, which turns with the part) and slides?: true (a ring or guide, not a tie; corners only); `route.check` then solves the shape the cable takes. A route with lengths passes through every anchor: `round` is refused with them. A flat cable (ribbon): section?: {kind: ribbon, width, thickness} (mm; no `od`, no lengths), with each anchor's normal?: [x,y,z] (the ribbon's face normal there, world, turning with the part): its face is held at those anchors and along each rounded corner (flat around the bend without a normal), and twists evenly between them. guide?: {occurrence, point: [x,y,z] on the edge before rounding, along: [x,y,z] pointing over the edge, normal: [x,y,z] out of the support face, radius: mm} — the rounded corner the installed cable wraps (the guide `route.check` reads): solving, `route.accept` and the Cable body keep the cable around it as the parts move — pushed, never pulled. Needs `od` and `lengths` or `cut_length`; not with a ribbon `section`. One undo step"
```

Native metadata comparison only; runtime compatibility is not verified.
