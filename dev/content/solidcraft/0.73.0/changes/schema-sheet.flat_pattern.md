{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sheet.flat_pattern — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sheet.flat_pattern.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sheet.flat_pattern.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FlatPocket/properties/outline_shape/$ref ` | **Not present** | ` "#/$defs/FlatShape" ` |
| ` /$defs/FlatPocket/properties/outline_shape/anyOf ` | ` [{"$ref": "#/$defs/FlatShape"}, {"type": "null"}] ` | **Not present** |
| ` /$defs/FlatPocket/properties/outline_shape/description ` | ` "Its compact outer contour, in a summary." ` | ` "The same contour exactly; in a summary, compactly." ` |
| ` /$defs/FlatPocket/required ` | ` ["cutout_shapes", "side", "depth_mm", "z0_mm", "z1_mm"] ` | ` ["outline_shape", "cutout_shapes", "side", "depth_mm", "z0_mm", "z1_mm"] ` |

Native metadata comparison only; runtime compatibility is not verified.
