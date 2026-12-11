{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "file.send_to_app — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-file.send_to_app.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/file.send_to_app.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "mesh_export",
  "id": "file.send_to_app",
  "label": "Send to App",
  "panel": "FILES",
  "params": "target: id or name from file.apps (only an app the user added in Send to App can be started; no command adds one); format?: 3mf|3mf-tagged|step|stl|sc (default: the app's own default; it must take it; sc: a copy of the whole design file, never the file you have open); bodies?: [names] (default: the selected bodies; not read for sc); name?: file name without extension, validated as for file.send_to_slicer (default: the design name and a distinguishing code; sc always adds a fresh -v<N>; not used with copy_to); copy_to?: a folder to keep the file in instead (made if missing): it is named after the design with the next free -v<N> and is never replaced, and the reply has `version` and `copy`; copy_overwrite?: bool (default false; with copy_to: one file named after the design, replaced each time); wait?: milliseconds to wait for the app to end, 0 to 10000 (default 0) → saves the file in this user's send folder, starts the app with its argument template ({file}, {name}, {dir}, {format}; no shell) and answers {path, bytes, format, app, pid}; with wait, an app that ended has exited, exit_code and, when it did not end with 0, app_error",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "INSERT"
}
```

Native metadata comparison only; runtime compatibility is not verified.
