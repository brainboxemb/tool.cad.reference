{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.solid_sweep — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-solid.solid_sweep.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/solid.solid_sweep.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sweep",
  "id": "solid.solid_sweep",
  "label": "Solid Sweep",
  "panel": "",
  "params": "The kernel builds the swept volume exactly or refuses what it cannot sweep yet by name. tool: body (the body carried; it stays as it is); motion?: path|slide|turn|screw (default path); path: path_sketch: sketch; path: [curve ids in order] (the tool's points follow the path from where the tool is, without turning: a ball, or a solid of revolution upright along a path in a plane square to its axis; along lines and arcs the path may turn corners, bend tighter than a ball and cross itself, and along lines alone any body a slide takes is carried); slide: direction: [x,y,z]; distance: expr; turn: origin?: [x,y,z] (a point on the axis, default the origin); axis?: [x,y,z] (default Z); angle: expr (right-handed about the axis, a whole turn at most); screw: as turn, angle any number of turns, and pitch: expr (the rise along the axis per whole turn); a negative angle turns the other way; operation?: new|new_component|join|cut|intersect (default new); keep_removed?: bool (a cut: the material taken is also a new body); component_name?; targets?: [body] (the bodies a join, cut or intersect works on, never the tool; default the active component's bodies but the tool); target_features?: [feature] (upstream features whose live bodies take part in a join, cut or intersect); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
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
