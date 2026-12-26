{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "joint.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-joint.list.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.list.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/moving_only/description ` | ` "Keep only joints that let something move: leave out rigid joints and suppressed joints (a\nsuppressed joint places nothing). Default: false." ` | `` "Keep only joints that let something move: leave out rigid joints, suppressed joints and\n`inactive` ones (they place nothing). Default: false." `` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/LinkInfo/properties/error/description ` | ` "Why the coupling can't be worked out now." ` | ` "Why the coupling, or the offset's expression, can't be worked out now." ` |
| ` /$defs/LinkInfo/properties/offset_expr ` | **Not present** | ` {"description": "The expression the offset follows, as typed (over the design's parameters, in b's units),\nwhen it was given as one: a parameter change moves the offset to what it gives.", "type": ["string", "null"]} ` |
| ` /$defs/ListedJoint/properties/angle ` | **Not present** | ` {"description": "The fixed turn from a's frame to b's about z, in degrees, before the joint's motion: the\nvalues turn b on from there. An angle relation's tilt from mated.", "format": "double", "type": "number"} ` |
| ` /$defs/ListedJoint/properties/inactive ` | See value pair 4 | See value pair 4 |
| ` /$defs/ListedJoint/required ` | ` ["id", "name", "type", "a", "b", "values", "flip", "offset", "offset_xy", "suppressed", "visible", "offset_axis_world", "frame_a", "frame_b"] ` | ` ["id", "name", "type", "a", "b", "values", "flip", "offset", "offset_xy", "angle", "suppressed", "visible", "offset_axis_world", "frame_a", "frame_b"] ` |

#### Value pair 4: ` /$defs/ListedJoint/properties/inactive `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Whether the joint places nothing now though it isn't suppressed itself: a part it joins is\nnot placed (the active configuration suppresses it, the pattern that placed it is\nsuppressed or rolled back, or nothing places the component it is in), or the position marker it is held from is rolled back. Left\nout when it isn't.",
  "type": "boolean"
}
```

Native metadata comparison only; runtime compatibility is not verified.
