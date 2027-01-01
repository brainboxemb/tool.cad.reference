{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.section — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-inspect.section.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.section.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"plane: XY|XZ|YZ | construction plane name or id | {origin, normal}; offset?: expr, how far the cut moves against the plane's normal as given (before any flip), so a positive distance cuts more away: into the part from a face's outward plane (XY: -Z, XZ: -Y, YZ: -X; negative moves it the other way); at?: expr, the cut's world coordinate on the named plane's axis (XY: Z, XZ: Y, YZ: X), instead of offset; flip?: bool (hide the other side; the plane stays where it is); slice?: expr, a thickness of 0 or more (hide both sides, keeping only a slab that thick centred on the plane, 0 for just the cut; it counts as two planes; without it, a plane made or moved hides one side); hatch?: bool (hatch the cut faces, in each body's colour; default true, or as it was with add or replace); add?: bool (add the plane to the section, starting one if there is none, instead of replacing it: each plane hides what lies on its positive side, so the section keeps only what every plane keeps, a quarter for two square planes; at most 6 planes, hidden ones included; the new plane takes the lowest id no plane has); replace?: a plane's id (move that plane to `plane`, keeping its id and the others; a hidden one is shown); or remove: a plane's id (take that plane out; the last turns the section off); or hide / show: a plane's id or [ids] (a hidden plane stays in the section and cuts nothing until shown); or folder: false (hide the Analysis folder: the planes on show stop cutting and come back with folder: true; while it is hidden, hide and show change only which planes come back, and a plane added or moved shows it again, with them, and so does adding a plane it would bring back, which adds none); or clear: true (all planes); save?: a name, to keep the plane made or moved as a saved section of that name too (one plane; replaces a saved section of that name; saved with the design). Each change is one undo step; the design is untouched unless `save` is given. follow?: true for a unique named construction plane, {feature,path} for a placed plane or axis, {body,face} or {body,edge} for an exact indexed pick, or {saved,plane} to reuse a support. Requires save. An explicit world plane, x_direction and pivot are kept relative to the support. Omit follow to fix a cut in world space. Returns section: the plane made {id, origin, normal, hatch, slice if a slice, and for a named plane axis and at} (null when the section is off, or for remove, hide, show and folder), planes: [{id, origin, normal, hidden, slice?}], every plane of the section by id, and folder: null, or while the folder is hidden the ids that come back with it"
```

**0.79.0**

```json
"box: {around?: [body or component names], space?: expr} | {min: [x,y,z], max: [x,y,z]} (hide everything outside a box square to the world axes: around the exact size of the parts named, or of every visible body, with `space` between on every side, default 5 mm; or from corner to corner in mm. It is three slices, one square to each axis, so it uses all 6 planes and replaces the section; with add it is refused while the section has planes; takes hatch and save, and nothing else), or plane: XY|XZ|YZ | construction plane name or id | {origin, normal}; offset?: expr, how far the cut moves against the plane's normal as given (before any flip), so a positive distance cuts more away: into the part from a face's outward plane (XY: -Z, XZ: -Y, YZ: -X; negative moves it the other way); at?: expr, the cut's world coordinate on the named plane's axis (XY: Z, XZ: Y, YZ: X), instead of offset; flip?: bool (hide the other side; the plane stays where it is); slice?: expr, a thickness of 0 or more (hide both sides, keeping only a slab that thick centred on the plane, 0 for just the cut; it counts as two planes; without it, a plane made or moved hides one side); hatch?: bool (hatch the cut faces, in each body's colour; default true, or as it was with add or replace); add?: bool (add the plane to the section, starting one if there is none, instead of replacing it: each plane hides what lies on its positive side, so the section keeps only what every plane keeps, a quarter for two square planes; at most 6 planes, hidden ones included; the new plane takes the lowest id no plane has); replace?: a plane's id (move that plane to `plane`, keeping its id and the others; a hidden one is shown); or remove: a plane's id (take that plane out; the last turns the section off); or hide / show: a plane's id or [ids] (a hidden plane stays in the section and cuts nothing until shown); or folder: false (hide the Analysis folder: the planes on show stop cutting and come back with folder: true; while it is hidden, hide and show change only which planes come back, and a plane added or moved shows it again, with them, and so does adding a plane it would bring back, which adds none); or clear: true (all planes); save?: a name, to keep the plane made or moved as a saved section of that name too (one plane, or a box's three; replaces a saved section of that name; saved with the design). Each change is one undo step; the design is untouched unless `save` is given. follow?: true for a unique named construction plane, {feature,path} for a placed plane or axis, {body,face} or {body,edge} for an exact indexed pick, or {saved,plane} to reuse a support. Requires save. An explicit world plane, x_direction and pivot are kept relative to the support. Omit follow to fix a cut in world space. Returns section: the plane made {id, origin, normal, hatch, slice if a slice, and for a named plane axis and at} (null when the section is off, or for remove, hide, show and folder), planes: [{id, origin, normal, hidden, slice?}], every plane of the section by id, box: {min, max, size, around?, note?} when the planes are the three slices of a box (note: no visible part reaches into it), and folder: null, or while the folder is hidden the ids that come back with it"
```

Native metadata comparison only; runtime compatibility is not verified.
