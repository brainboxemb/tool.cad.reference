{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "view.visual_style — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-view.visual_style.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.visual_style.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/VisualStyle/enum ` | ` ["shaded_with_edges", "shaded", "wireframe", "shaded_with_hidden_edges"] ` | ` ["shaded_with_edges", "shaded", "wireframe", "shaded_with_hidden_edges", "shaded_with_sharp_edges", "shaded_with_faint_tangents"] ` |
| ` /properties/style/description ` | `` "`shaded_with_edges`, `shaded`, `wireframe` or `shaded_with_hidden_edges`." `` | `` "`shaded_with_edges`, `shaded`, `wireframe`, `shaded_with_hidden_edges`, `shaded_with_sharp_edges` or\n`shaded_with_faint_tangents`. The last two styles hide or lighten tangent joins while keeping sharp edges and outlines." `` |

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/VisualStyle/enum ` | ` ["shaded_with_edges", "shaded", "wireframe", "shaded_with_hidden_edges"] ` | ` ["shaded_with_edges", "shaded", "wireframe", "shaded_with_hidden_edges", "shaded_with_sharp_edges", "shaded_with_faint_tangents"] ` |
| ` /properties/index/description ` | `` "0 for `shaded_with_edges`, 1 for `shaded`, 2 for `wireframe`, 3 for `shaded_with_hidden_edges`." `` | `` "0 for `shaded_with_edges`, 1 for `shaded`, 2 for `wireframe`, 3 for `shaded_with_hidden_edges`,\n4 for `shaded_with_sharp_edges`, 5 for `shaded_with_faint_tangents`." `` |

Native metadata comparison only; runtime compatibility is not verified.
