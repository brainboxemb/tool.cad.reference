{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "config.row — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-config.row.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/config.row.md)

[Current command](../commands/config.row.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/index ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/index `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "Move the row, which must exist, to this place in the table (0 is the first row); the other\nrows keep their order. `from`, `values` and `rename` are then not used. Default: the row\nstays where it is.",
  "format": "uint64",
  "minimum": 0,
  "type": "integer"
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/ConfigTableRow/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ConfigTarget/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
