{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.tspline.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline",
  "label": "T-spline Surface",
  "panel": "CREATE",
  "params": "size: [width, height] in mm along the plane's x and y; plane?: an origin plane, a construction plane, or {origin, x_dir, y_dir} / {origin, normal} (default XY); spans?: [along x, along y] grid squares, 1 to 64 each (default [4, 4]); degree?: 1|3 (default 3: smooth; 1: flat squares with creases between); centred?: bool (default true: the grid's middle on the plane's origin; false: its corner); sides?: 3 to 8 (default 4, the rectangle; another number makes a regular polygon inscribed in the size's ellipse, a corner along +y, of one chart per side round a star point at its middle, each a kite of spans[0] × spans[0] squares, spans[1] not read; a cubic polygon needs 2 spans or more). A flat sheet whose control points you then move (`surface.tspline.move_points`) and whose squares you split (`surface.tspline.split`) and merge (`surface.tspline.merge`); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "T-spline Surface",
      "tab": "Surface"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SURFACE"
}
```

Native metadata comparison only; runtime compatibility is not verified.
