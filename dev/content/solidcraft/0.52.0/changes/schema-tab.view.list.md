{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "tab.view.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-tab.view.list.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/tab.view.list.md)

[Current command](../commands/tab.view.list.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/collapsed ` | **Not present** | `` {"description": "Whether the shown design's views are folded into its tab: asked for (`tab.view.collapse`),\nthen (from the window) as they are after the call; `tab.view.list` says it too.", "type": ["boolean", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
