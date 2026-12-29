{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "sketch.delete — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/registry-sketch.delete.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.delete.md)

## Registry fields

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.76.0**

```json
"entities: [curve, point, constraint, group, 3D curve or link ids] (a link's id deletes its curves and points; a group's id or its axis line ungroups the group; its last member takes the group and its axis with it; every member of the group open for Edit Group Contents closes it first, so the curves drawn in it go too); preserve_projection_link?: bool (default false: break what remains of a partially deleted projection into normal geometry; but true when the delete takes the last piece cut from a projected edge: that edge's hidden source goes too, and the link stays for its other edges). With true, leave deleted source edges out and keep the rest linked where identifiable; otherwise break it off (listed in `broken_links` with why). Deleting part of a sketch pattern releases it: the copies left stay as ordinary geometry (listed in `released_patterns`); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works"
```

**0.77.0**

```json
"entities: [curve, point, constraint, group, 3D curve or link ids] (a link's id deletes its curves and points; a group's id or its axis line ungroups the group; its last member takes the group and its axis with it; every member of the group open for Edit Group Contents closes it first, so the curves drawn in it go too); preserve_projection_link?: bool (default false: break what remains of a partially deleted projection or text into normal geometry; but true when the delete takes the last piece cut from a projected edge: that edge's hidden source goes too, and the link stays for its other edges). With true, leave deleted source edges out and keep the rest linked where identifiable; otherwise break it off (listed in `broken_links` with why). Deleting part of a sketch pattern releases it: the copies left stay as ordinary geometry (listed in `released_patterns`); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works"
```

Native metadata comparison only; runtime compatibility is not verified.
