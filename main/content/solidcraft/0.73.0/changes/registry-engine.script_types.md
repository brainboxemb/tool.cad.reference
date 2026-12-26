{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "engine.script_types — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-engine.script_types.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/engine.script_types.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "engine.script_types",
  "label": "Script Types",
  "panel": "",
  "params": "commands?: [ids or families, e.g. \"solid.box\", \"sketch\"]. Returns {declarations, commands}: the TypeScript declarations (.d.ts) of what a run_script script can call, generated from the command registry: each command as a function taking its parameters as one object (its input schema as the type) and returning its result (its output schema), plus check, expect and cmd. Left out, every command (over a megabyte); give the families you use. Read-only.",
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
