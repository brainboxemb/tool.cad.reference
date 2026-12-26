{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "plugin.last_failure — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-plugin.last_failure.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/plugin.last_failure.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "plugin.last_failure",
  "label": "Plugin Last Failure",
  "panel": "",
  "params": "No parameters. For a plugin's own code: its last failed run ({entry, at_ms, message}) until a run of it succeeds, so it can say in its panel what went wrong last time (a memory or time limit, a refused permission); null when there is none, and outside a plugin run. Needs no command group",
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
