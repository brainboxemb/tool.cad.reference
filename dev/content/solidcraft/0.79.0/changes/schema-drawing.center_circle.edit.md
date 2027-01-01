{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.center_circle.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-drawing.center_circle.edit.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.center_circle.edit.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/from_centre ` | **Not present** | ` {"default": null, "description": "Whether the radial lines start at the circle's centre. Left out: as it is.", "type": ["boolean", "null"]} ` |
| ` /properties/overshoot_mm/default ` | **Not present** | ` null ` |
| ` /properties/overshoot_mm/description ` | **Not present** | ` "Left out: as it is." ` |
| ` /properties/overshoot_mm/type ` | ` "number" ` | ` ["number", "null"] ` |
| ` /required ` | ` ["circle", "overshoot_mm"] ` | ` ["circle"] ` |

Native metadata comparison only; runtime compatibility is not verified.
