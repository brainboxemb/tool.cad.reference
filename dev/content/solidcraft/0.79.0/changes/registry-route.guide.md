{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "route.guide — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-route.guide.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/route.guide.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "trace",
  "id": "route.guide",
  "label": "Round the Cable by an Edge",
  "panel": "",
  "params": "route: id|name; edge: [x,y,z] a world point within 0.001 mm of just one edge as shown. Pick an end arc or tangent edge of an outside quarter round to read its radius, or a sharp convex right angle with radius: mm for a virtual round (the part stays sharp). flip?: true swaps the two face directions, not the obstacle. The guide extends indefinitely along the edge. It does not set a minimum cable bend radius or check the part for interference: use `route.check` with `solved_against`. Needs the route's `od` and `lengths`. → route, name, guide: {occurrence, point, normal, along, radius}. Kept like `route.edit`'s `guide`. One undo step",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
