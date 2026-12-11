{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "edit.undo — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-edit.undo.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/edit.undo.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/undone_steps ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/undone_steps `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "How many commands this one step took back, when it grouped more than one (an agent chat\nmessage's changes, grouped when the message ended or the tab changed; Move/Copy).\n`edit.redo` puts them all back.",
  "format": "uint",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
