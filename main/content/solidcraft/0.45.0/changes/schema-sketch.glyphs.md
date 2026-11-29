{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.glyphs — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.glyphs.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.glyphs.md)

[Current command](../commands/sketch.glyphs.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/planar_dof ` | **Not present** | ` {"description": "The planar sketch's own degrees of freedom, its drawn 3D curves' left out (#10608).", "format": "uint", "minimum": 0, "type": "integer"} ` |
| ` /required ` | ` ["sketch", "glyphs", "dof", "fully_constrained", "conflicts"] ` | ` ["sketch", "glyphs", "dof", "planar_dof", "fully_constrained", "conflicts"] ` |

Native metadata comparison only; runtime compatibility is not verified.
