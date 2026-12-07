{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "route.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-route.list.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/route.list.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "route.list",
  "label": "List Cable Routes",
  "panel": "",
  "params": "→ routes: [{route, name, od?, anchors: [{state: at, anchor, occurrence: name, path, at: [x,y,z] world, radius?, round} | {state: broken, anchor, reason: path|point|component|source}]}]: every saved route, each anchor where it sits now or why it cannot be read. Use `path` as `occurrence` and `at` as `point` when reusing a listed anchor. Read-only",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
