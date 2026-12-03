{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "sheet.flat_pattern — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-sheet.flat_pattern.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/sheet.flat_pattern.md)

[Current command](../commands/sheet.flat_pattern.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/summary ` | **Not present** | ` {"default": false, "description": "Return compact outlines and cut-outs instead of duplicate point lists. Default: false.", "type": "boolean"} ` |

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/FlatPocket/properties/cutouts/description ` | ` "Islands inside it that keep their material, as points within 0.001 mm." ` | ` "Islands inside it that keep their material, as points within 0.001 mm (omitted in a summary)." ` |
| ` /$defs/FlatPocket/properties/cutouts/type ` | ` "array" ` | ` ["array", "null"] ` |
| ` /$defs/FlatPocket/properties/outline/description ` | ` "Its outer contour, as points within 0.001 mm." ` | ` "Its outer contour, as points within 0.001 mm (omitted in a summary)." ` |
| ` /$defs/FlatPocket/properties/outline/type ` | ` "array" ` | ` ["array", "null"] ` |
| ` /$defs/FlatPocket/properties/outline_shape ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FlatShape"}, {"type": "null"}], "description": "Its compact outer contour, in a summary."} ` |
| ` /$defs/FlatPocket/required ` | ` ["outline", "cutouts", "cutout_shapes", "side", "depth_mm", "z0_mm", "z1_mm"] ` | ` ["cutout_shapes", "side", "depth_mm", "z0_mm", "z1_mm"] ` |
| ` /properties/cutouts/description ` | ` "The cut-outs through the sheet, as points within 0.001 mm." ` | ` "The cut-outs through the sheet, as points within 0.001 mm (omitted in a summary)." ` |
| ` /properties/cutouts/type ` | ` "array" ` | ` ["array", "null"] ` |
| ` /properties/outline/description ` | ` "The outer contours, one per piece, as points within 0.001 mm." ` | ` "The outer contours, one per piece, as points within 0.001 mm (omitted in a summary)." ` |
| ` /properties/outline/type ` | ` "array" ` | ` ["array", "null"] ` |
| ` /properties/outline_shapes ` | **Not present** | ` {"description": "The compact outer contours, one per piece, in a summary.", "items": {"$ref": "#/$defs/FlatShape"}, "type": ["array", "null"]} ` |
| ` /required ` | ` ["body", "rule", "thickness", "k_factor", "flat_size_mm", "outline", "cutouts", "cutout_shapes", "pockets", "bends", "unfolded", "perforations", "bend_zones"] ` | ` ["body", "rule", "thickness", "k_factor", "flat_size_mm", "cutout_shapes", "pockets", "bends", "unfolded", "perforations", "bend_zones"] ` |

Native metadata comparison only; runtime compatibility is not verified.
