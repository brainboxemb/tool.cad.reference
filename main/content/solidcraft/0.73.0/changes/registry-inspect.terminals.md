{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.terminals — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-inspect.terminals.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.terminals.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "inspect.terminals",
  "label": "Find Terminals",
  "panel": "",
  "params": "bodies?: [names] (default every solid body); max_area?: mm² (above 0, default 25: the largest flat face that counts); max_diameter?: mm (above 0, default 5: the widest round pin or socket that counts) → bodies: [{body, tips: [{face, center (the centroid of its area; can lie outside an L-shaped or ring-shaped face), point_inside (somewhere in the face), normal, area_mm2}] (small plane faces bounded by convex edges only: a pad's top, a pin's end, a plug's tip; smallest first), floors: [same] (bounded by concave edges only: a socket's or a pocket's floor), pins: [{faces, origin, axis, radius_mm, length_mm}] (whole round bosses), sockets: [same] (whole round holes)}] (each body with a terminal, world coordinates), max_area_mm2, max_diameter_mm, unchecked: [{body, reason}] (mesh bodies, bodies the kernel refused). Found on the exact faces; a pad joined flush to its trace is listed as one face with its trace, if the two together are within `max_area`; each sloped face of a chamfered end is a tip of its own, and the end is the one facing along the pin",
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
