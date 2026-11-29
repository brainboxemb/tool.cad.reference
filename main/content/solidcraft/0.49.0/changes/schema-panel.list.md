{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "panel.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-panel.list.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/panel.list.md)

[Current command](../commands/panel.list.md)

## Output: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /$defs/PanelFeatures/properties/collapse_keeps_bottom ` | **Not present** | ` {"default": false, "description": "Collapsed while floating, the header shows where the expanded panel's bottom edge is,\ninstead of where its top edge is. Expanding grows it upward again.", "type": "boolean"} ` |
| ` /$defs/PanelFeatures/required ` | ` ["collapsible", "closable", "hot_closable", "popout", "tabbable", "multi_instance"] ` | ` ["collapsible", "closable", "hot_closable", "popout", "tabbable", "multi_instance", "collapse_keeps_bottom"] ` |
| ` /$defs/PanelSpec/properties/features/default/collapse_keeps_bottom ` | **Not present** | ` false ` |

Native metadata comparison only; runtime compatibility is not verified.
