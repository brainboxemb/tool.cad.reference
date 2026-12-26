{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "edit.restore_checkpoint — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-edit.restore_checkpoint.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/edit.restore_checkpoint.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/expected_revision ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/expected_revision `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "If given, refuse the restore (without modifying the design) unless the active design's\ncurrent `document.revision` equals this value. Not with `forget`.",
  "format": "uint64",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
