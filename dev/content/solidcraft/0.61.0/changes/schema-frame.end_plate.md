{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "frame.end_plate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-frame.end_plate.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/frame.end_plate.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/ChamfersParams/properties/bottom/description ` | ` "The outline's edges on the face against the member." ` | ` "The Top Chamfer: the outline's edges on the member side, the face welded to the member." ` |
| ` /$defs/ChamfersParams/properties/hole_bottom/description ` | ` "The holes' edges on the face against the member." ` | ` "The Hole Top Chamfer: the holes' edges on the member side." ` |
| ` /$defs/ChamfersParams/properties/hole_top/description ` | ` "The holes' edges on the outer face." ` | ` "The Hole Bottom Chamfer: the holes' edges on the face away from the member." ` |
| ` /$defs/ChamfersParams/properties/top/description ` | ` "The outline's edges on the outer face." ` | `` "The Bottom Chamfer: the outline's edges on the face away from the member, towards the beam\nit bolts to (named `top` in older files)." `` |

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/component/description ` | `` "The component an extrude made with `operation: new_component`. Left out otherwise." `` | `` "The component a feature made with `operation: new_component`. Left out otherwise." `` |
| ` /properties/note/description ` | ` "An informational message when a hole's start moved to the first face." ` | ` "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302)." ` |

Native metadata comparison only; runtime compatibility is not verified.
