{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "browser.show_hidden_at — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-browser.show_hidden_at.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/browser.show_hidden_at.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "browser.show_hidden_at",
  "label": "Show Hidden Body Under Cursor",
  "panel": "",
  "params": "origin: [x, y, z] mm, direction: [x, y, z] (a ray in world space; the app casts it under the cursor when the command is started by its key, unbound by default) → {body, point}: shows the nearest hidden body the ray meets, found on its exact faces; pressed again, the next one behind it. Refused when no hidden body is on the ray",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
