{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "engine.commands — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-engine.commands.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/engine.commands.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
""
```

**0.73.0**

```json
"no parameters → [{id, label, tab, panel, icon, shortcut, params, enabled, state: {checked, pressed}, disabled_reason, planned?}]: every command in toolbar order, then the runtime entries of the installed plugins. params is the command's description as prose; enabled says whether it can run now, and disabled_reason why not (null when it can). engine.describe gives one command's schemas"
```

Native metadata comparison only; runtime compatibility is not verified.
