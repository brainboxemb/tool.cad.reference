{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.revolve — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-solid.revolve.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.revolve.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Create", "in_menu": false, "label": "Revolve", "tab": "Model"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"axis: sketch line id | x | y (sketch axes) | X|Y|Z (world) | {type: world, axis: X|Y|Z} (as returned by timeline.inspect) | {sketch, curve} (a line of another sketch, followed in that sketch) | construction axis name (followed when edited) | {origin, dir} (origin: numbers or length expressions, followed when parameters change) | {edge|face: [x,y,z]} (a straight or circular edge, or a cylinder, cone or torus face: about its axis, followed as the model changes); angle?: expr (default 360 deg); angle2?: expr (Two Sides: the other side's angle); direction?: symmetric (angle split either side, independent of axis direction); convention?: sketch_normal|legacy_axis_start (default sketch_normal; legacy retains older angular starts); to?: [x,y,z] (To Object: turn until that face, vertex or point), or a plane or construction point the revolve follows when it moves: {plane: XY|name} or a plane's name (a plane through the axis: turns to the first half of it met; a plane that does not hold the axis is refused), {construct_point: name}; sketch?, profiles? | face: [x,y,z] (a planar body face as the profile) and face_body?: name (whose face, where faces of several bodies meet) and fixed?: true (the face's plane as a fixed plane, as solid.extrude's), operation?: new|join|cut|intersect|new_component (new_component: the new body in a new component under the active one, which stays active; the feature belongs to that component), component_name?: string (with new_component: the component's name; default Component1, Component2…), new_component?: bool (true: as operation new_component; false, in timeline.redefine: take the feature out of the component it started), touching?, keep_removed?: bool (as solid.extrude's), targets?, name?, body_name?"
```

**0.73.0**

```json
"axis: sketch line id | x | y (sketch axes) | X|Y|Z (world) | {type: world, axis: X|Y|Z} (as returned by timeline.inspect) | {sketch, curve} (a line of another sketch, followed in that sketch) | construction axis name (followed when edited) | {origin, dir} (origin: numbers or length expressions, followed when parameters change) | {edge|face: [x,y,z]} (a straight or circular edge, or a cylinder, cone or torus face: about its axis, followed as the model changes); angle?: expr (default 360 deg; positive turns the profile towards the sketch normal's side, whichever way the axis points); angle2?: expr (Two Sides: the other side's angle); direction?: symmetric (angle split either side, independent of axis direction); convention?: sketch_normal|legacy_axis_start (default sketch_normal; legacy retains older angular starts); to?: [x,y,z] (To Object: turn until that face, vertex or point), or a plane or construction point the revolve follows when it moves: {plane: XY|name} or a plane's name (a plane through the axis: turns to the first half of it met; a plane that does not hold the axis: the solid ends in it, each point of the profile turning until it meets it), {construct_point: name}, or {face:[x,y,z]} (a planar face, whose plane the solid ends in, as a plane that does not hold the axis); sketch?, profiles? | face: [x,y,z] (a planar body face as the profile) and face_body?: name (whose face, where faces of several bodies meet) and fixed?: true (the face's plane as a fixed plane, as solid.extrude's), operation?: new|join|cut|intersect|new_component (new_component: the new body in a new component under the active one, which stays active; the feature belongs to that component), component_name?: string (with new_component: the component's name; default Component1, Component2…), new_component?: bool (true: as operation new_component; false, in timeline.redefine: take the feature out of the component it started), touching?, keep_removed?: bool (as solid.extrude's), targets?; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab); all_bodies_touched?: bool (the window's All. True with no targets: a Join, Cut or Intersect takes no default of the command's own, such as the body a profile's face is on or only the shown bodies, and changes every body it touches at each rebuild, hidden or not; a command with no such default works as without it); with all_bodies_touched, a Cut or Intersect from a profile on the face of a body in a component inside the active one still changes only the bodies of that component"
```

Native metadata comparison only; runtime compatibility is not verified.
