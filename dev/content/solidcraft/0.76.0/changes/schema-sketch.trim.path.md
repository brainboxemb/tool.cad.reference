{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.trim.path — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-sketch.trim.path.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.trim.path.md)

## Output: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /properties/released_patterns ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/released_patterns `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "The ids of the sketch patterns the trims released (in a `dry_run`, would release): their copies are ordinary geometry now, and\nno longer follow the pattern's quantity or spacing. Left out when there is none.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
