{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "form.prototype.interpolate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/registry-form.prototype.interpolate.html"
}

**Added** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.interpolate.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.prototype.interpolate",
  "label": "Interpolate Form",
  "panel": "",
  "params": "vertices?: distinct indices, all points when empty. Moves these control points, and their symmetry partners, until the surface passes through where they are now, within 1e-6 mm; the other control points stay. Frozen points stay and are not solved for; a trim wall's rim is left out. The reply's interpolate gives points (solved for), held (frozen), moved, largest_move, before and deviation (mm). Any number of points on an unrefined Form, at most 256 on a refined one. Refused with Match, on a Form Surface (its guide points are on the surface), in Edit Face (its points are the control net of a CAD face), when the surface passes through the points already and when no points bring it through. One undoable edit.",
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
