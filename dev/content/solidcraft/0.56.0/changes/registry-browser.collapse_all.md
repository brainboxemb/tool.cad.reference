{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "browser.collapse_all — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-browser.collapse_all.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/browser.collapse_all.md)

[Current command](../commands/browser.collapse_all.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` shortcut ` | ` null ` | ` "Alt+Shift+C" ` |

#### Value pair 1: ` params `

**0.54.1**

```json
"path?: [occurrence ids] (that placement's branch); component?: id; omit both for the whole tree: every placement, folder and group at every level. The row it starts from (the design row for the whole tree) stays open, so its first level remains visible. Display only; not an undo step → open, open_by_default, closed_by_default"
```

**0.56.0**

```json
"path?: [occurrence ids] (that placement's branch); component?: id; folder?: bodies|sketches|construction; group?: id; omit all for the whole tree: every placement, folder and group at every level. The row it starts from (the design row for the whole tree) stays open, so its first level remains visible. Display only; not an undo step → open, open_by_default, closed_by_default"
```

Native metadata comparison only; runtime compatibility is not verified.
