{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "edit.checkpoint — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-edit.checkpoint.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/edit.checkpoint.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties ` | **Not present** | ` {"internal": {"default": null, "description": "True to take an internal temporary checkpoint that does not count toward or evict the\nuser's 16 milestone slots. Default: false.", "type": ["boolean", "null"]}} ` |

#### Value pair 1: ` /description `

**0.61.0**

```json
"`edit.checkpoint` takes no parameters: it remembers the design, the active sketch and the\nundo history, to go back to with `edit.restore_checkpoint`. The last 16 are kept, the oldest\ndropped first."
```

**0.73.0**

```json
"`edit.checkpoint`: remembers the design, the active sketch and the undo history, to go back\nto with `edit.restore_checkpoint`. Ordinary user checkpoints keep the last 16 (oldest dropped\nfirst); `internal: true` takes a temporary internal checkpoint that does not count toward or\nevict the 16 user slots."
```

Native metadata comparison only; runtime compatibility is not verified.
