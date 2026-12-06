{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "browser.expand_all — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-browser.expand_all.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/browser.expand_all.md)

[Current command](../commands/browser.expand_all.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` shortcut ` | ` null ` | ` "Alt+Shift+E" ` |

#### Value pair 1: ` params `

**0.54.1**

```json
"path?: [occurrence ids] (that placement and its descendants); component?: id (that component's own folders); omit both for the whole tree, including folders that start closed (Origin, Named Views, Features). Display only: open/closed rows are not saved in the design and are not an undo step → open, open_by_default, closed_by_default"
```

**0.56.0**

```json
"path?: [occurrence ids] (that placement and its descendants); component?: id (that component's own folders); folder?: bodies|sketches|construction (that folder and its groups, scoped by path or component); group?: id (that group and its nested subgroups, optionally scoped by path or component); omit all for the whole tree, including folders that start closed (Origin, Named Views, Features). Display only: open/closed rows are not saved in the design and are not an undo step → open, open_by_default, closed_by_default"
```

Native metadata comparison only; runtime compatibility is not verified.
