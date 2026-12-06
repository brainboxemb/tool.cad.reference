{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "browser.find — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-browser.find.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/browser.find.md)

[Current command](../commands/browser.find.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"text?: what the names hold, ignoring case (with * for any text or ? for any one character it must match the whole name: *:1 ends in :1; at most 256 characters); kinds?: [component|body|sketch|construction|joint|canvas] (default every kind; give text, kinds or both) → {found: [{kind, name, key, path, item?}], total, incomplete}: every placement of a component is its own match, path is the placement it is in, item is what select.set takes (a joint or canvas has none; its key is its id); at most 10000 listed, total counts them all"
```

**0.56.0**

```json
"text?: what the names hold, ignoring case (with * for any text or ? for any one character it must match the whole name: *:1 ends in :1; at most 256 characters); kinds?: [component|body|sketch|construction|joint|canvas|feature|group] (default every kind; give text, kinds or both) → {found: [{kind, name, key, path, item?}], total, incomplete}: every placement of a component is its own match, path is the placement it is in, item is what select.set takes (a joint, canvas or group has none; its key is its id); at most 10000 listed, total counts them all"
```

Native metadata comparison only; runtime compatibility is not verified.
