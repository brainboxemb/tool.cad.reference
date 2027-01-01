{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "browser.toggle_bodies — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-browser.toggle_bodies.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/browser.toggle_bodies.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "browser.toggle_bodies",
  "label": "Show/Hide All Bodies",
  "panel": "",
  "params": "(no parameters) hides every body that shows, whatever is selected; run again, it shows exactly those bodies and leaves alone the ones that were hidden before or were made since. Showing one of them another way ends that: the next run hides all bodies again. Refused when no body shows and this command hid none. Folders, placements, sketches and an Isolate keep their state. What it hid is remembered while the design is open; the view is saved with the design and undone like browser.visibility",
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
