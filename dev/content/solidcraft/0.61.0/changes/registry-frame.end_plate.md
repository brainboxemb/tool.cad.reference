{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "frame.end_plate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-frame.end_plate.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/frame.end_plate.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"faces: [{face:[x,y,z],body,index,path?,number?}] planar end faces of frame members, picked in world mm (1–256): any flat end, square or cut about one profile axis; the first that fits sets the type's profile and cut, and ends of another profile or cut, picked twice, or already on another Endplate Connector are left out (listed in the reply's left_out with the reason; none fitting is refused); number: the end's number in the plate names (default: one past the highest); mark?: the type's mark (default the next free EP-n); plate?: {x0,x1,y0,y1 (the outline from the profile's centre along its x and y), thickness, hole? (default the bolt's clearance: M4 4.5, M5 5.5, M6 6.6, M8 9, M10 11, M12 up the bolt + 2), edge_limit? (the Hole Edge Limit: the least distance from a hole's edge to the plate's edge, for editing and the checks; default 0), chamfer?: {corner?,top?,bottom?,hole_top?,hole_bottom?}} (default: the section's bounding box and 20 mm all round, 10 thick, no chamfers); holes?: [{x,y,vertical?}] (at most 64, shared by both plates; vertical: the slot runs along y); bolt? (default 16); slot?: the end plate's slot length centre to centre (default 0: round holes); face_plate?: {plate's fields, slot?} (default none; hole defaults to the end plate's); direction?: outward|inward (default inward: the member is cut back by the plates' thickness; outward: the plates stand past the end). One end plate body per end, named `<mark>.<number>`, and `<mark>.<number> FP` for its face plate. Common name/body_names fields supported. → left_out: [{index, reason}]"
```

**0.61.0**

```json
"faces: [{face:[x,y,z],body,index,path?,number?}] planar end faces of frame members, picked in world mm (1–256): any flat end, square or cut about one profile axis; the first that fits sets the type's profile and cut, and ends of another profile or cut, picked twice, or already on another Endplate Connector are left out (listed in the reply's left_out with the reason; none fitting is refused); number: the end's number in the plate names (default: one past the highest); mark?: the type's mark (default the next free EP-n); plate?: {x0,x1,y0,y1 (the outline from the profile's centre along its x and y), thickness, hole? (default the bolt's clearance: M4 4.5, M5 5.5, M6 6.6, M8 9, M10 11, M12 up the bolt + 2), edge_limit? (the Hole Edge Limit: the least distance from a hole's edge to the plate's edge, for editing and the checks; default 0), chamfer?: {corner?, bottom? (the Top Chamfer: the member side, welded to it), top? (the Bottom Chamfer: the face away from the member), hole_bottom?, hole_top? (the same for the holes)}} (default: the section's bounding box and 20 mm all round, 10 thick, no chamfers); holes?: [{x,y,vertical?}] (at most 64, shared by both plates; vertical: the slot runs along y); bolt? (default 16); slot?: the end plate's slot length centre to centre (default 0: round holes); face_plate?: {plate's fields, slot?} (default none; hole defaults to the end plate's); direction?: outward|inward (default inward: the member is cut back by the plates' thickness; outward: the plates stand past the end). One end plate body per end, named `<mark>.<number>`, and `<mark>.<number> FP` for its face plate. Common name/body_names fields supported. → left_out: [{index, reason}]"
```

Native metadata comparison only; runtime compatibility is not verified.
