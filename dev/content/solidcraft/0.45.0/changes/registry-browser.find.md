{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "browser.find — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-browser.find.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/browser.find.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "filter",
  "id": "browser.find",
  "label": "Search the Browser",
  "panel": "",
  "params": "text?: what the names hold, ignoring case (with * for any text or ? for any one character it must match the whole name: *:1 ends in :1; at most 256 characters); kinds?: [component|body|sketch|construction|joint] (default every kind; give text, kinds or both) → {found: [{kind, name, key, path, item?}], total, incomplete}: every placement of a component is its own match, path is the placement it is in, item is what select.set takes (a joint has none; its key is its id); at most 10000 listed, total counts them all",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
