{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-drawing.view.inspect.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/ConfigurationResult/properties/errors/description ` | `` "The features its row fails to build that the design builds, each as `name: error`, as\n`config.activate` lists them." `` | `` "The features its row, or its thread symbols, fail to build that the design builds, each as `name: error`, as\n`config.activate` lists them." `` |
| ` /$defs/ExtentsResult/properties/provenance/description ` | `` "`display_mesh`, `flat_pattern` or `cut_faces`; with a placeholder, why: `past_walk_limit`,\n`no_bodies`, `not_placed`, `nothing_chosen`, `no_flat`, `cut_away`, `not_cut` or `no_cut_faces`." `` | `` "`display_mesh`, `flat_pattern` or `cut_faces`; with a placeholder, why: `past_walk_limit`,\n`no_bodies`, `not_placed`, `nothing_chosen`, `no_flat`, `cut_away`, `not_cut`, `no_cut_faces`\nor `tessellation_failed`." `` |
| ` /$defs/LabelResult/properties/show_cutting_line ` | **Not present** | ` {"description": "Whether its cutting line is drawn on its parent; left out for a view that isn't a section.", "type": ["boolean", "null"]} ` |
| ` /$defs/SettingsResult/properties/thread_symbols ` | **Not present** | ` {"$ref": "#/$defs/SettingResult2", "description": "Whether it draws the design's modeled threads as thread symbols."} ` |
| ` /$defs/SettingsResult/required ` | ` ["scale", "visual_style", "reference_style", "reference_hides_model", "tangent_edges", "line_group", "occurrences", "hide", "hide_bodies", "shows", "exploded", "pose", "overlays", "configuration"] ` | ` ["scale", "visual_style", "reference_style", "reference_hides_model", "tangent_edges", "line_group", "occurrences", "hide", "hide_bodies", "shows", "exploded", "pose", "overlays", "configuration", "thread_symbols"] ` |

Native metadata comparison only; runtime compatibility is not verified.
