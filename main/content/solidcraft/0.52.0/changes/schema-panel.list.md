{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "panel.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-panel.list.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/panel.list.md)

[Current command](../commands/panel.list.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/PanelSpec/properties/bottom_always_open ` | **Not present** | `` {"default": false, "description": "A Bottom card that never collapses to its header, though its height may vary\n([`PanelRegistry::set_bottom_heights`]): its own controls raise and lower it.", "type": "boolean"} `` |
| ` /$defs/PanelSpec/required ` | ` ["kind", "title_key", "icon", "allowed_zones", "default_zone", "min_size", "default_size", "max_size", "edge_rule", "surface", "features", "side_height_policy", "fixed_bottom_height", "header_actions", "text_heavy"] ` | ` ["kind", "title_key", "icon", "allowed_zones", "default_zone", "min_size", "default_size", "max_size", "edge_rule", "surface", "features", "side_height_policy", "fixed_bottom_height", "bottom_always_open", "header_actions", "text_heavy"] ` |

Native metadata comparison only; runtime compatibility is not verified.
