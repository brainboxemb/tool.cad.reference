{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "plugin.install — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-plugin.install.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/plugin.install.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/PanelSpec/properties/on_show ` | **Not present** | ` {"description": "Read-only entry invoked on each opening, under panel listener restrictions.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
