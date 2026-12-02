{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "selection.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-selection.delete.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/selection.delete.md)

[Current command](../commands/selection.delete.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/emptied_ink_sketches ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/emptied_ink_sketches `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "The ids of sketches removed as they became empty when their ink strokes were deleted.\nThese sketches are also included by name in `deleted`.",
  "items": {
    "format": "uint64",
    "minimum": 0,
    "type": "integer"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
