{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.options — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sketch.options.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/sketch.options.md)

[Current command](../commands/sketch.options.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/show_control_polygons ` | **Not present** | ` {"description": "Show the sides of spline control polygons.", "type": ["boolean", "null"]} ` |

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/SketchOptions/properties/show_control_polygons ` | **Not present** | ` {"description": "Spline control polygons are shown.", "type": "boolean"} ` |
| ` /$defs/SketchOptions/required ` | ` ["show_profile", "show_points", "show_dimensions", "show_constraints", "show_projected", "show_construction", "grid", "snap", "slice", "sketch_3d"] ` | ` ["show_profile", "show_points", "show_dimensions", "show_constraints", "show_projected", "show_construction", "show_control_polygons", "grid", "snap", "slice", "sketch_3d"] ` |

Native metadata comparison only; runtime compatibility is not verified.
