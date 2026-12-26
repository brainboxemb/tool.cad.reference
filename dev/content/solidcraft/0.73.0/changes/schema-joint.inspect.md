{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "joint.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-joint.inspect.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.inspect.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/moving_only/description ` | `` "As `joint.list`'s: leave out rigid and suppressed joints. Not used with `joint`." `` | `` "As `joint.list`'s: leave out rigid, suppressed and inactive joints. Not used with `joint`." `` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/InspectedJoint/properties/inactive ` | **Not present** | `` {"description": "As in `joint.list`: the joint places nothing now though it isn't suppressed itself. Left\nout when it isn't so.", "type": "boolean"} `` |
| ` /$defs/JointLink/properties/error/description ` | ` "Why the coupling can't be worked out now." ` | ` "Why the coupling, or the offset's expression, can't be worked out now." ` |
| ` /$defs/JointLink/properties/offset_expr ` | **Not present** | ` {"description": "The expression the offset follows, as typed (over the design's parameters, in b's units),\nwhen it was given as one: a parameter change moves the offset to what it gives.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
