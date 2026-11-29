{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "drawing.dimension.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-drawing.dimension.inspect.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/drawing.dimension.inspect.md)

[Current command](../commands/drawing.dimension.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /$defs/MemberResult/description ` | ` "One of a chain's members as the model has it now." ` | ` "One of a chain's or a set's members as the model has it now." ` |
| ` /properties/members/description ` | ` "A chain's members, from its first point to its last." ` | ` "A chain's members, from its first point to its last, or a set's, one for each target in its order." ` |
| ` /properties/text/description ` | `` "What it shows: its text with `{value}` filled in, else the number in the drawing's units;\nnone for a chain, which shows its members'." `` | `` "What it shows: its text with `{value}` filled in, else the number in the drawing's units;\nnone for a chain or a set, which show their members'." `` |
| ` /properties/value/description ` | ` "What it reads: model millimetres, or degrees for an angle; a chain's overall." ` | ` "What it reads: model millimetres, or degrees for an angle; a chain's overall, a set's farthest target." ` |

Native metadata comparison only; runtime compatibility is not verified.
