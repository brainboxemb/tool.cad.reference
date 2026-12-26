{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "browser.swap_visibility — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-browser.swap_visibility.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/browser.swap_visibility.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "browser.swap_visibility",
  "label": "Swap Shown and Hidden",
  "panel": "",
  "params": "origin_shown?: bool (whether the design's Origin folder shows while the design keeps no choice of its own: the app's Origin preference; default true). Everything Show All would show (bodies, placements, sketches and their copies on other placements, construction geometry, origin items, joints, cable routes) is hidden if it shows now and shown if it is hidden, in one undo step; what shows is judged with its folders and placements. Ends any Isolate. Run again with nothing changed in between, it puts back the view exactly as it was",
  "ribbon": [],
  "shortcut": "Ctrl+Shift+B",
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
