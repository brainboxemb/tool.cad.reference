{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "edit.restore_checkpoint — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-edit.restore_checkpoint.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/edit.restore_checkpoint.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"checkpoint: id; forget?: bool (true = drop it without going back). Goes back to it, undo history included. Restoring uses it and every later checkpoint up: take a new one to go back again. Forgetting drops only it"
```

**0.61.0**

```json
"checkpoint: id; forget?: bool (true = drop it without going back); keep?: bool (true = it and the later checkpoints stay, to go back to again). Goes back to it, undo history included. Without keep, restoring uses it and every later checkpoint up: take a new one to go back again. Forgetting drops only it"
```

Native metadata comparison only; runtime compatibility is not verified.
