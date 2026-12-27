{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "construct.plane.midplane — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-construct.plane.midplane.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.plane.midplane.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /description ` | ` "Add a construction plane halfway between two planes: midway between parallel ones, else\nthrough the line where they meet, halving the angle between them." ` | ` "Add a construction plane halfway between two planes: midway between parallel ones, else\nthrough the line where they meet, halving the smaller angle between them." ` |
| ` /properties/other_bisector ` | **Not present** | ` {"default": null, "description": "Of planes that meet, halve the larger angle, not the smaller: the plane square to the usual\none (default false). Refused for parallel planes, which have one midplane.", "type": ["boolean", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
