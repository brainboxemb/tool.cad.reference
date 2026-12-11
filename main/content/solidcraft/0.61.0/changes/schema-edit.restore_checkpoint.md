{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "edit.restore_checkpoint — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-edit.restore_checkpoint.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/edit.restore_checkpoint.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /description ` | `` "Go back to a checkpoint, undo history included; or, with `forget`, drop it without going\nback. Going back uses it up and every later checkpoint with it: take a new one to go back\nagain. Forgetting drops only this one." `` | `` "Go back to a checkpoint, undo history included; or, with `forget`, drop it without going\nback. Going back uses it up and every later checkpoint with it: take a new one to go back\nagain, or give `keep`. Forgetting drops only this one." `` |
| ` /properties/keep ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/keep `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "default": null,
  "description": "True to keep the checkpoint and the later ones when going back, so each can be restored\nagain (build one alternative, go back, build another, restore the better one). Not with\n`forget`. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
