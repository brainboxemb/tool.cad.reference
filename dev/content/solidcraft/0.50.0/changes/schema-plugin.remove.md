{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "plugin.remove — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-plugin.remove.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/plugin.remove.md)

[Current command](../commands/plugin.remove.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/remove_user_data ` | **Not present** | ` {"default": false, "description": "Remove this plugin's per-user settings too. Omitted or false keeps them.", "type": "boolean"} ` |

Native metadata comparison only; runtime compatibility is not verified.
