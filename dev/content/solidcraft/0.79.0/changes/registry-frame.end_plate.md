{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "frame.end_plate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-frame.end_plate.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/frame.end_plate.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"faces: [{face:[x,y,z],body,index,path?,number?}] planar end faces of frame members, picked in world mm (1–256): any flat end, square or cut about one profile axis; the first that fits sets the type's profile and cut, and ends of another profile or cut, picked twice, or already on another Endplate Connector are left out (listed in the reply's left_out with the reason; none fitting is refused); number: the end's number in the plate names (default: one past the highest); mark?: the type's mark (default the next free EP-n); plate?: {x0,x1,y0,y1 (the outline from the profile's centre along its x and y), thickness, hole? (default the bolt's clearance: M4 4.5, M5 5.5, M6 6.6, M8 9, M10 11, M12 up the bolt + 2), edge_limit? (the Hole Edge Limit: the least distance from a hole's edge to the plate's edge, for editing and the checks; default 0), chamfer?: {corner?, bottom? (the Top Chamfer: the member side, welded to it), top? (the Bottom Chamfer: the face away from the member), hole_bottom?, hole_top? (the same for the holes)}} (default: the bounding box of every end's section where its member meets the plate, and 20 mm all round, 10 thick, no chamfers); holes?: [{x,y,vertical?}] (at most 64, shared by both plates; vertical: the slot runs along y); bolt? (default 16); slot?: the end plate's slot length centre to centre (default 0: round holes); face_plate?: {plate's fields, slot?} (default none; hole defaults to the end plate's); mating?: {hole?, slot?, hole_top?, hole_bottom?} the Mating Surface: holes cut through the member face each end plate bolts to, found by itself per end (default none; hole defaults to the end plate's, the rest to 0; not with face_plate; a redefine that leaves it out keeps the type's unless it gives a face plate, null takes it off); direction?: outward|inward (default inward: the member is cut back by the plates' thickness; outward: the plates stand past the end). One end plate body per end, named `<mark>.<number>`, and `<mark>.<number> FP` for its face plate; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab) → left_out: [{index, reason}]"
```

**0.79.0**

```json
"faces: [{face:[x,y,z],body,index,path?,number?,turn?}] planar end faces of frame members, picked in world mm (1–256): any flat end, square or cut about one profile axis; the first that fits sets the type's profile and cut, and ends of another profile or cut, picked twice, or already on another Endplate Connector are left out (listed in the reply's left_out with the reason; none fitting is refused); number: the end's number in the plate names (default: one past the highest); turn: degrees the end's plates, their holes and mating holes are turned about the profile's centre, anticlockwise seen from outside the member (default 0; 180 flips them; the member stays); mark?: the type's mark (default the next EP-n no other type has and no body is called after); plate?: {x0,x1,y0,y1 (the outline from the profile's centre along its x and y), thickness, hole? (default the bolt's clearance: M4 4.5, M5 5.5, M6 6.6, M8 9, M10 11, M12 up the bolt + 2), edge_limit? (the Hole Edge Limit: the least distance from a hole's edge to the plate's edge, for editing and the checks; default 0), chamfer?: {corner?, bottom? (the Top Chamfer: the member side, welded to it), top? (the Bottom Chamfer: the face away from the member), hole_bottom?, hole_top? (the same for the holes)}} (default: the bounding box of every end's section where its member meets the plate, and 20 mm all round, 10 thick, no chamfers); holes?: [{x,y,vertical?}] (at most 64, shared by both plates; vertical: the slot runs along y); bolt? (default 16); slot?: the end plate's slot length centre to centre (default 0: round holes); face_plate?: {plate's fields, slot?} (default none; hole defaults to the end plate's); mating?: {hole?, slot?, hole_top?, hole_bottom?} the Mating Surface: holes cut through the member face each end plate bolts to, found by itself per end (default none; hole defaults to the end plate's, the rest to 0; not with face_plate; a redefine that leaves it out keeps the type's unless it gives a face plate, null takes it off); direction?: outward|inward (default inward: the member is cut back by the plates' thickness; outward: the plates stand past the end). One end plate body per end, named `<mark>.<number>`, and `<mark>.<number> FP` for its face plate; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab) → left_out: [{index, reason}]"
```

Native metadata comparison only; runtime compatibility is not verified.
