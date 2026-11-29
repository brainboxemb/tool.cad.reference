{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "plugin.remove — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/registry-plugin.remove.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/plugin.remove.md)

[Current command](../commands/plugin.remove.md)

## Registry fields

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` params ` | ` "id: installed plugin id; removes its folder and stored grants without executing code" ` | ` "id: installed plugin id, remove_user_data: optional bool (omitted or false keeps per-user settings, true deletes them too); removes its folder and stored grants without executing code or prompting" ` |

Native metadata comparison only; runtime compatibility is not verified.
