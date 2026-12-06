{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "plugin.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-plugin.inspect.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/plugin.inspect.md)

[Current command](../commands/plugin.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/PanelSpec/properties/initially_visible ` | **Not present** | `` {"description": "`false` keeps the panel out of the dock until the plugin calls `show-panel(id, true)`.", "type": "boolean"} `` |

Native metadata comparison only; runtime compatibility is not verified.
