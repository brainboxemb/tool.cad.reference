{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "solid.wedge — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-solid.wedge.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/solid.wedge.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "wedge",
  "id": "solid.wedge",
  "label": "Wedge",
  "panel": "CREATE",
  "params": "length, width, height: expr (the box along x, y, z); top_x_min, top_x_max, top_z_min, top_z_max: expr (the x and z spans of the face at y = width, from the corner); corner?: [x,y,z] (numbers in mm or length expressions; default: the origin); operation?: new|join|cut|intersect|new_component (new_component: the new body in a new component under the active one, which stays active; the feature belongs to that component), component_name?: string (with new_component: the component's name; default Component1, Component2…), new_component?: bool (true: as operation new_component; false, in timeline.redefine: take the feature out of the component it started), touching?, keep_removed?: bool (as solid.extrude's), targets?: [body], name?, body_name?",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

Native metadata comparison only; runtime compatibility is not verified.
