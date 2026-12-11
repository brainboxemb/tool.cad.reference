{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "solid.coil — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-solid.coil.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.coil.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"diameter (optional when axis is a circular edge, a cylinder face or a flat end face with a round outline: it then follows that circle); two of revolutions (or turns), height, pitch; height_measure?: center_line|overall (what height measures: the helix's centre line, the default, or end to end; overall with square ends needs pitch); section_size (a circle's diameter, a square's or an equilateral triangle's side); section?: circular|square|triangle (a triangle points at the axis); section_position?: inside|center|outside; base?: [x,y,z] (numbers in mm or length expressions; default: the origin); axis?: X|Y|Z|[x,y,z]|revolve axis reference|{face: [x,y,z]} on a flat end face (the coil starts at the face's centre, or its round outline's, and grows along its outward normal; reversed grows into the body) (default Z; use {type: sketch_axis, axis: x|y} for the profile sketch's axis; picked references supply their base and stay linked); start_angle?; clockwise?: bool; reversed?: bool (grow against the axis; the hand set by clockwise is kept); end_cut?: axial|square (the wire's ends in a plane through the axis, the default, or square to the wire); sketch? (a sketch; its plane is the section plane, so its placement sets the radius and start phase), profiles? (default: all; one closed profile without holes); operation?, targets?, name?, body_name?"
```

**0.61.0**

```json
"diameter (optional when axis is a circular edge, a cylinder face or a flat end face with a round outline: it then follows that circle); two of revolutions (or turns), height, pitch; height_measure?: center_line|overall (what height measures: the helix's centre line, the default, or end to end; overall with square ends needs pitch); section_size (a circle's diameter, a square's or an equilateral triangle's side); section?: circular|square|triangle (a triangle points at the axis); section_position?: inside|center|outside; base?: [x,y,z] (numbers in mm or length expressions; default: the origin); axis?: X|Y|Z|[x,y,z]|revolve axis reference|{face: [x,y,z]} on a flat end face (the coil starts at the face's centre, or its round outline's, and grows along its outward normal; reversed grows into the body) (default Z; use {type: sketch_axis, axis: x|y} for the profile sketch's axis; picked references supply their base and stay linked); start_angle?; clockwise?: bool; reversed?: bool (grow against the axis; the hand set by clockwise is kept); end_cut?: axial|square (the wire's ends in a plane through the axis, the default, or square to the wire); sketch? (a sketch; its plane is the section plane, so its placement sets the radius and start phase), profiles? (default: all; one closed profile without holes); operation?: new|join|cut|intersect|new_component (new_component: the new body in a new component under the active one, which stays active; the feature belongs to that component), component_name?: string (with new_component: the component's name; default Component1, Component2…), new_component?: bool (true: as operation new_component; false, in timeline.redefine: take the feature out of the component it started), keep_removed?: bool (a cut only: each body the cut takes material from also gives a new body of that material; default false), targets?, name?, body_name?"
```

Native metadata comparison only; runtime compatibility is not verified.
