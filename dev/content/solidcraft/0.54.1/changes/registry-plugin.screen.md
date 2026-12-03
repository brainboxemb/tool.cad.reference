{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "plugin.screen — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-plugin.screen.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/plugin.screen.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "plugin.screen",
  "label": "Plugin Screen",
  "panel": "",
  "params": "plugin: id of a live-screen plugin (screen@0.1); body?, point?: [x, y, z] in mm on a face of that body (omit both to clear) → {plugin, body?, face?}: marks the face the plugin's screen is drawn on, kept with the design by the face's persistent name so edits that keep the face keep the screen; one face per plugin, replacing the last; solid bodies only. The app shows the plugin's frames on it while the screen runs",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
