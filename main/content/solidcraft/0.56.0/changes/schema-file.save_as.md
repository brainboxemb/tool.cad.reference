{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "file.save_as — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-file.save_as.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/file.save_as.md)

[Current command](../commands/file.save_as.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/cache_level ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/cache_level `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "How hard this save compresses the saved model (the evaluated bodies kept in a container):\na whole number from 1 (fastest) to 9 (smallest). Default: 6. Only the size of the file\nand the time to save change; every release opens any level. The handler refuses a\nnumber outside the range.",
  "maximum": 9,
  "minimum": 1,
  "type": "integer"
}
```

Native metadata comparison only; runtime compatibility is not verified.
