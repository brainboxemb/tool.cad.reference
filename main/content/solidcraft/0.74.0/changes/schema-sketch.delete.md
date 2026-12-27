{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "sketch.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-sketch.delete.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.delete.md)

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /properties/released_patterns ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/released_patterns `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "description": "The ids of the sketch patterns the delete released: the copies left are ordinary geometry\nnow, and no longer follow the pattern's quantity or spacing. Left out when there is none.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
