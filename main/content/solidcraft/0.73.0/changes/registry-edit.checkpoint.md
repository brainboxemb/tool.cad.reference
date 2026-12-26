{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "edit.checkpoint — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-edit.checkpoint.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/edit.checkpoint.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Design", "in_menu": true, "label": "Checkpoint", "tab": "Manage"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"→ {checkpoint: id}: remember the design, active editors and undo history (restore with edit.restore_checkpoint; the last 16 are kept, the oldest dropped first)"
```

**0.73.0**

```json
"internal?: bool (true = temporary internal checkpoint that does not count toward or evict the 16 user slots) → {checkpoint: id}: remember the design, active editors and undo history (restore with edit.restore_checkpoint; the last 16 user checkpoints are kept, the oldest dropped first)"
```

Native metadata comparison only; runtime compatibility is not verified.
