{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "doc.recover — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/registry-doc.recover.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/doc.recover.md)

[Current command](../commands/doc.recover.md)

## Registry fields

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.48.1**

```json
"id (from doc.recovery_list); dir?; discard?: bool (delete the entry once open) — opens it with its file path, unsaved"
```

**0.49.0**

```json
"id (from doc.recovery_list); dir?; discard?: bool (delete the entry once open); linked_bodies?: all|folder (a design saved without the bodies of its linked designs, whose copy lacks a link's bodies: which linked design files are read for them, as doc.open's `linked_bodies`; default all) — opens it with its file path, unsaved; → warnings name each link not read"
```

Native metadata comparison only; runtime compatibility is not verified.
