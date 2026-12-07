{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "file.insert_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-file.insert_step.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/file.insert_step.md)

[Current command](../commands/file.insert_step.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/structure ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/structure `

**0.56.0**

Not present.

**0.57.0**

```json
{
  "description": "With `split_to_files`: true (the default when splitting) keeps each linked assembly's\ncomponents, as `component.insert_design` with `structure: true`. False puts every body of\na linked assembly into that one component. Refused without `split_to_files`.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
