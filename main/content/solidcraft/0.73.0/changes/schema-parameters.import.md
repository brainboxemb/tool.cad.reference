{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parameters.import — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-parameters.import.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/parameters.import.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/mate_warnings ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/mate_warnings `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "One line for each assembly joint (mate) that held before the import and no longer does:\nits name, the occurrences it joins and how far off it is, in the design's length unit.\nThe import itself is kept. Left out when every joint still holds.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
