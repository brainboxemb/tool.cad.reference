{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "sheet.flat_pattern — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-sheet.flat_pattern.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/sheet.flat_pattern.md)

## Output: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /properties/bend_zones/description ` | `` "Each bend zone's bounding box, `[min x, max x, min y, max y]` in mm." `` | `` "One box per original bend in order, `[min x, max x, min y, max y]` in mm, or `null` if the whole zone was cut away." `` |
| ` /properties/bend_zones/items/type ` | ` "array" ` | ` ["array", "null"] ` |

Native metadata comparison only; runtime compatibility is not verified.
