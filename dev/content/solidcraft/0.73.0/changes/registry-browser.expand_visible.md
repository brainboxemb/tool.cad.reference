{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "browser.expand_visible — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-browser.expand_visible.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/browser.expand_visible.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "folder",
  "id": "browser.expand_visible",
  "label": "Expand All Visible",
  "panel": "",
  "params": "path?: [occurrence ids] (that placement and its descendants); component?: id (that component's own folders); folder?: bodies|sketches|construction (that folder and its groups, scoped by path or component); group?: id (that group and its nested subgroups, optionally scoped by path or component); omit all for the whole tree; expands only visible branches by eye state and collapses hidden rows and non-visibility folders (Document Settings, Named Views, Features). Display only: open/closed rows are not saved in the design and are not an undo step → open, open_by_default, closed_by_default, close",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
