{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.tab_slot — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-solid.tab_slot.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.tab_slot.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Modify", "in_menu": true, "label": "Tab and Slot", "tab": "Model"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"tab_plates: [plate] (the plates that get tabs; a plate is a body name or {body, near: [x,y,z], key?}, near choosing between several contact planes, key a whole number from 1 that names the plate's tabs or slots and is kept on an edit; plates without one get the next free key); slot_plates: [plate] (the plates that get slots); count?: expr (tabs per stretch, a whole number 1 to 100; default: as many as fit); spacing?: expr (center to center between tabs, instead of count); tab_width?: expr (default 3 x the tab plate's thickness); end_distance?: expr (from a stretch's end to the nearest tab; default the tab width); clearance?: expr (the room at each end of a tab in its slot, along the edge; default 0.1 mm); thickness_clearance?: expr (the room each side of a tab's faces in its slot, across the tab plate's thickness; default the clearance); protrusion?: expr (how far a tab stands out past the slot plate's far face; default 0); seed?: expr (whole number, default 1000; the same seed gives the same tab widths); width_jitter?: expr (vary each tab's width by up to this much either way, default 0 = off; not under a tenth of the tab width, never past the end distances, same layout on both plates); tip_chamfer?: expr (chamfers the two outer corners of each tab's free end so tabs enter the slots easily, default 0 = off; the slot is not chamfered; refused at half the tab width or more, or at the tab's length or more); relief?: none|dogbone|tbone (router reliefs at the joint's inside corners, so a router bit's round leaves room for the square tab: dogbone, a round across each corner; tbone, a round into one wall of each corner; default none, a laser joint; needs bit_diameter); bit_diameter?: expr (the router bit's diameter, more than 0; only with a relief; a slot the bit is wider than is left out as bit_too_wide, one whose corner reliefs meet along a wall as reliefs_meet); relief_side?: longer|shorter (tbone only: which wall each relief bites, as Dogbone's side; default longer); relief_tab_roots?: bool (also relieve each tab's two roots on the tab plate; only with a relief; default true); next_plate_key?: integer (the lowest key a new plate may get; stored by the feature so an edit never reuses a removed plate's key); name?. Every tab plate is tried against every slot plate; a pair that cannot be cut is skipped and named. A pair with a sheet metal plate waits for the sheet metal route, not built yet (sheet_route_not_built). Not for mesh bodies"
```

**0.73.0**

```json
"tab_plates: [plate] (the plates that get tabs; a plate is a body name or {body, near: [x,y,z], key?}, near choosing between several contact planes, key a whole number from 1 that names the plate's tabs or slots and is kept on an edit; plates without one get the next free key); slot_plates: [plate] (the plates that get slots); count?: expr (tabs per stretch, a whole number 1 to 100; default: as many as fit); spacing?: expr (center to center between tabs, instead of count); tab_width?: expr (default 3 x the tab plate's thickness); end_distance?: expr (from a stretch's end to the nearest tab; default the tab width); clearance?: expr (the room at each end of a tab in its slot, along the edge; default 0.1 mm); thickness_clearance?: expr (the room each side of a tab's faces in its slot, across the tab plate's thickness; default the clearance); protrusion?: expr (how far a tab stands out past the slot plate's far face; default 0); seed?: expr (whole number, default 1000; the same seed gives the same tab widths); width_jitter?: expr (vary each tab's width by up to this much either way, default 0 = off; not under a tenth of the tab width, never past the end distances, same layout on both plates); tip_chamfer?: expr (chamfers the two outer corners of each tab's free end so tabs enter the slots easily, default 0 = off; the slot is not chamfered; refused at half the tab width or more, or at the tab's length or more); relief?: none|dogbone|tbone (router reliefs at the joint's inside corners, so a router bit's round leaves room for the square tab: dogbone, a round across each corner; tbone, a round into one wall of each corner; default none, a laser joint; needs bit_diameter); bit_diameter?: expr (the router bit's diameter, more than 0; only with a relief; a slot the bit is wider than is left out as bit_too_wide, one whose corner reliefs meet along a wall as reliefs_meet); relief_side?: longer|shorter (tbone only: which wall each relief bites, as Dogbone's side; default longer); relief_tab_roots?: bool (also relieve each tab's two roots on the tab plate; only with a relief; default true); next_plate_key?: integer (the lowest key a new plate may get; stored by the feature so an edit never reuses a removed plate's key). Every tab plate is tried against every slot plate; a pair that cannot be cut is skipped and named. A pair with a sheet metal plate waits for the sheet metal route, not built yet (sheet_route_not_built). Not for mesh bodies; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
