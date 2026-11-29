{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.offset — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.offset.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.offset.md)

[Current command](../commands/sketch.offset.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/OffsetSide/properties/param/description ` | `` "The parameter that drives it; `null` for a trimmed offset, which is not linked to its\nsource and has no distance to drive." `` | `` "The parameter that drives it; `null` when this side has no distance of its own." `` |
| ` /properties/param/description ` | `` "The parameter that drives the primary distance; `null` when only trimmed offsets were\nmade." `` | `` "The parameter that drives the primary distance; `null` when the offset made no\ndistance of its own." `` |
| ` /properties/warning ` | ` {"description": "Set when a distance that names a parameter drives nothing, because the offset was trimmed\nand so is not linked to its source (#12294).", "type": ["string", "null"]} ` | **Not present** |

Native metadata comparison only; runtime compatibility is not verified.
