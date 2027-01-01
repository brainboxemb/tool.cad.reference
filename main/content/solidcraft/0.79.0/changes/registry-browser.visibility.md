{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "browser.visibility — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-browser.visibility.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/browser.visibility.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"visible: bool; items?: [sketch id (a number) or name | body name | construction name | joint name | joint origin name | O|X|Y|Z|XY|XZ|YZ] (text is a name first, so a body named 1 is that body; text that names nothing is read as an id); or joints?: [joint id or name | joint origin name | {origin: name}] (glyphs only. A joint takes precedence over a joint origin of the same name); or routes?: [cable route id or name] (their centrelines; their Cable bodies stay as they are); or features?: [feature id or name] (the bodies they made; path?: [occurrence ids] for only that placement's); or folder?: bodies|sketches|construction|origin|joints|routes|all (all of it; showing also shows its browser folders and groups, and `all` takes in the occurrence hides too); or tree_folders?: [browser folder or group key: c0/bodies, o:4/sketches, o:4/origin, c0/g7, c0/joints, c0/routes, c0/canvases, c0/point_clouds, c0/annotations, or one kind in it: c0/annotations/dimensions|frames|datums|notes|welds, or one weld's symbol: c0/annotations/welds/<weld id>] (the folder or group itself: its items keep their own state; component origin items use o:4/origin/XY etc. in items), contents?: bool (with tree_folders of groups, Bodies folders, Sketches folders or the Canvases folder only, such as c0/g7, c0/bodies, o:4/sketches or c0/canvases: also the groups inside them and every item in them, in one step); or paths?: [[occurrence ids]] (exact placements and descendants), isolate?: bool (with paths or items of bodies, and visible:true: everything else is hidden, other placements as placements); or unisolate?: bool (with visible:true and no target: put back what the isolates since the last unisolate hid, or with none in effect show every body and placement, as folder:bodies does; sketches, construction items and joints stay as they are). A sketch a feature uses is not drawn: the sketch of solid.extrude, solid.revolve, solid.cell_grid, solid.living_hinge, sheet.tab or sheet.bead, of solid.hole at sketch points (not single:true), of sheet.flange as a base or contour flange or as its profile, or of sheet.perforate's outline. A hidden component, Sketches folder or group hides every sketch in it, used or not. Otherwise the sketch just before the history marker is drawn anyway, unless it was hidden with items. Showing a used sketch with items keeps it drawn until it is hidden. Saved with the design and undone like any other change (the camera is not). → changed: how many hide or show settings really changed (a body, placement, sketch, construction or origin item, joint, joint origin, cable route, canvas, folder or group already as asked is not counted; not given by an isolate); hidden_by_folder?: [{body, folder}] (bodies asked to show that a hidden browser folder or group still hides; show it with tree_folders)"
```

**0.79.0**

```json
"visible: bool; items?: [sketch id (a number) or name | body name | construction name | joint name | joint origin name | O|X|Y|Z|XY|XZ|YZ] (text is a name first, so a body named 1 is that body; text that names nothing is read as an id); or joints?: [joint id or name | joint origin name | {origin: name}] (glyphs only. A joint takes precedence over a joint origin of the same name); or routes?: [cable route id or name] (their centrelines; their Cable bodies stay as they are); or features?: [feature id or name] (the bodies they made; path?: [occurrence ids] for only that placement's); or folder?: bodies|sketches|construction|origin|joints|routes|all (all of it; showing also shows its browser folders and groups, and `all` takes in the occurrence hides too); or tree_folders?: [browser folder or group key: c0/bodies, o:4/sketches, o:4/origin, c0/g7, c0/joints, o:4/joints (the joints a subassembly owns), c0/routes, c0/canvases, c0/point_clouds, c0/annotations, or one kind in it: c0/annotations/dimensions|frames|datums|notes|welds, or one weld's symbol: c0/annotations/welds/<weld id>] (the folder or group itself: its items keep their own state; component origin items use o:4/origin/XY etc. in items), contents?: bool (with tree_folders of groups, Bodies folders, Sketches folders or the Canvases folder only, such as c0/g7, c0/bodies, o:4/sketches or c0/canvases: also the groups inside them and every item in them, in one step); or paths?: [[occurrence ids]] (exact placements and descendants: hiding and then showing one leaves the bodies hidden one by one below it hidden; showing one that is not hidden itself, or whose bodies are all hidden one by one, shows them), isolate?: bool (with visible:true. With paths or items of bodies: everything else is hidden, other placements as placements. With items that are all sketches, or all construction items: the others in that Browser folder of the component are hidden and nothing else changes); or unisolate?: bool (with visible:true and no target: put back what the isolates since the last unisolate hid, or with none in effect show every body and placement, as folder:bodies does; sketches, construction items and joints stay as they are). A sketch a feature uses is not drawn: the sketch of solid.extrude, solid.revolve, solid.cell_grid, solid.living_hinge, sheet.tab or sheet.bead, of solid.hole at sketch points (not single:true), of sheet.flange as a base or contour flange or as its profile, or of sheet.perforate's outline. A hidden component, Sketches folder or group hides every sketch in it, used or not. Otherwise the sketch just before the history marker is drawn anyway, unless it was hidden with items. Showing a used sketch with items keeps it drawn until it is hidden. Saved with the design and undone like any other change (the camera is not). → changed: how many hide or show settings really changed (a body, placement, sketch, construction or origin item, joint, joint origin, cable route, canvas, folder or group already as asked is not counted; not given by an isolate); hidden_by_folder?: [{body, folder}] (bodies asked to show that a hidden browser folder or group still hides; show it with tree_folders)"
```

Native metadata comparison only; runtime compatibility is not verified.
