{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "route.create — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-route.create.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/route.create.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "trace",
  "id": "route.create",
  "label": "New Cable Route",
  "panel": "",
  "params": "anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true}…] (2…64, in order along the route, as `route.check` takes them); name? (default: Route and the first number no route has); od?: the cable's outside diameter (mm, above 0) → route (its id), name, anchors. Each anchor is resolved to the part as shown and kept in that part's local coordinates. A component name must select one placement. If an occurrence has several parent placements, give the full occurrence path. A rounded corner needs its own `radius`. A part under a linked source also keeps the source's fingerprint, so a re-sourced link breaks the anchor instead of silently moving the point. One undo step",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
