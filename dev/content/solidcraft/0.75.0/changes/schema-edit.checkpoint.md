{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "edit.checkpoint — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-edit.checkpoint.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/edit.checkpoint.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/held ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /description `

**0.74.0**

```json
"`edit.checkpoint`: remembers the design, the active sketch and the undo history, to go back\nto with `edit.restore_checkpoint`. Ordinary user checkpoints keep the last 16 (oldest dropped\nfirst); `internal: true` takes a temporary internal checkpoint that does not count toward or\nevict the 16 user slots."
```

**0.75.0**

```json
"`edit.checkpoint`: remembers the design, the active sketch and the undo history, to go back\nto with `edit.restore_checkpoint`. Ordinary user checkpoints keep the last 16 (oldest dropped\nfirst); `internal: true` takes a temporary internal checkpoint that does not count toward or\nevict the 16 user slots. `held: true` is for a tool that goes back to it itself: no other\ncheckpoint pushes it out, and it pushes out none."
```

#### Value pair 2: ` /properties/held `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "default": null,
  "description": "True to take the checkpoint a tool itself goes back to while it runs: an internal one that\ntakes no place of the others, ordinary or internal, and that none of them pushes out. Drop\nit at the end (`edit.restore_checkpoint` with `forget`): the last 16 held are kept. Default:\nfalse.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/held ` | **Not present** | `` {"description": "`edit.checkpoint` with `held` only: true, as the checkpoint is held.", "type": ["boolean", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
