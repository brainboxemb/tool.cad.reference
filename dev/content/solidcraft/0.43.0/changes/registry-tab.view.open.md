{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "tab.view.open — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/registry-tab.view.open.html"
}

**Added** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Current command](../commands/tab.view.open.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "new",
  "id": "tab.view.open",
  "label": "Open Another View",
  "panel": "",
  "params": "kind?: model|sketch|sheet|render|animation (default: the active view's kind); subject?: the sketch or sheet id; reuse?: bool (default: true with a subject) → the request, id: the view now shown; the window opens a sub-tab of the shown design; never edits the design or opens a dialog",
  "shortcut": "Ctrl+T",
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
