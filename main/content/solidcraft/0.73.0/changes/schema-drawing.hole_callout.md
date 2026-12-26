{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.hole_callout — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.hole_callout.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.hole_callout.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/CountPlaceParam/oneOf ` | `` [{"const": "before", "description": "Before its first line: `2× Ø6 THRU`.", "type": "string"}, {"const": "after", "description": "After its first line: `Ø6 THRU (x2)`.", "type": "string"}] `` | `` [{"const": "before", "description": "Before its first line: `2× ⌀6 THRU`.", "type": "string"}, {"const": "after", "description": "After its first line: `⌀6 THRU (x2)`.", "type": "string"}] `` |
| ` /properties/count/description ` | `` "Where the count of holes alike goes: `before` (the default, `2× Ø6 THRU`) or `after`\n(`Ø6 THRU (x2)`)." `` | `` "Where the count of holes alike goes: `before` (the default, `2× ⌀6 THRU`) or `after`\n(`⌀6 THRU (x2)`)." `` |

Native metadata comparison only; runtime compatibility is not verified.
