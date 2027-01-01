{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "solid.rib — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-solid.rib.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.rib.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"operation?: join (default) or new (keep fitted walls separate); sketch, curves: [open curve ids, in order]; thickness (across the sketch plane, or across the curves when normal); depth? (default: to the next face); fillet? (root radius where each wall meets the part, default 0, only with operation join); draft?: angle (default zero, positive narrows both wall faces along the pull); pull?: X|Y|Z|[x,y,z] (default against growth); flip?: bool (fill to the other side); direction?: in_plane|normal|custom; growth?: [x,y,z] (unitless), {axis: name}, {edge: [x,y,z]} or {sketch, curve} (required with custom, one straight run, no extend or symmetric, thickness perpendicular to wall); extend?: bool (run the curves' open ends on to the body; default false); whole_curves?: bool (default true: in the plane, the wall's side along the curves follows them exactly, one face per spline or ellipse, and the far side too with a depth the body does not cut short; along the normal, both sides are the curves' exact offsets, one face per spline or ellipse on each side; false: they follow samples of the curves, as ribs saved before it keep); symmetric?: bool (grow to both sides of the curves, or of the sketch plane with direction normal; default false); copies_keep_side?: bool (default true: with direction normal, a mirrored or patterned copy of a one-sided wall grows to the side of the sketch the wall took; false: each copy decides again, as ribs saved before it keep); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

**0.79.0**

```json
"operation?: join (default) or new (keep fitted walls separate); sketch, curves: [open curve ids, in order]; thickness (across the sketch plane, or across the curves when normal); depth? (default: to the next face); fillet? (root radius where each wall meets the part, default 0, only with operation join); draft?: angle (default zero, positive narrows both wall faces along the pull); pull?: X|Y|Z|[x,y,z] (default against growth); flip?: bool (fill to the other side); direction?: in_plane|normal|custom; growth?: [x,y,z] (unitless), {axis: name}, {edge: [x,y,z]} or {sketch, curve} (required with custom, one straight run, no extend or symmetric, thickness perpendicular to wall); extend?: bool (run the curves' open ends on to the body; default false); start_mode?, end_mode?: auto (follow extend), sketch, distance, support; start_offset?, end_offset?: trim along the path in distance mode (negative extends), optional gap in support mode; whole_curves?: bool (default true: in the plane, the wall's side along the curves follows them exactly, one face per spline or ellipse, and the far side too with a depth the body does not cut short; along the normal, both sides are the curves' exact offsets, one face per spline or ellipse on each side; false: they follow samples of the curves, as ribs saved before it keep); symmetric?: bool (grow to both sides of the curves, or of the sketch plane with direction normal; default false); copies_keep_side?: bool (default true: with direction normal, a mirrored or patterned copy of a one-sided wall grows to the side of the sketch the wall took; false: each copy decides again, as ribs saved before it keep); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
