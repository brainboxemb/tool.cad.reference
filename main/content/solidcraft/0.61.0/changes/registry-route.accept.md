{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "route.accept — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-route.accept.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/route.accept.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "checkpoint",
  "id": "route.accept",
  "label": "Accept Cable Installation",
  "panel": "",
  "params": "route: id|name (a route with its lengths) → route, name, spans, length_mm: the cable's solved shape where the parts are placed now, kept on the route as the installation the user accepted. Route Check's pose chain and the Cable body's rebuild are seeded from it, so a cable with two mirror shapes follows the installed side instead of whichever side a cold solve lands on; Route Check's reply says which it did (shape.followed_accepted). Editing the route's anchors or lengths clears the acceptance. One undo step",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
