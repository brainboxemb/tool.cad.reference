{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "plugin.run — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-plugin.run.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/plugin.run.md)

[Current command](../commands/plugin.run.md)

## Registry fields

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.43.0**

```json
"path, approval: exact hash from plugin.inspect after reviewing permissions, entry, params?: JSON; explicit native Wasm component execution, one undo step; errors discard all edits"
```

**0.45.0**

```json
"path, approval: exact hash from plugin.inspect after reviewing permissions, entry, params?: JSON, named?: bool (refusals name the missing grant and how to approve it); explicit native Wasm component execution, one undo step; errors discard all edits"
```

Native metadata comparison only; runtime compatibility is not verified.
