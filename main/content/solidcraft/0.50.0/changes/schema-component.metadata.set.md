{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "component.metadata.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-component.metadata.set.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/component.metadata.set.md)

[Current command](../commands/component.metadata.set.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/finish ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/finish `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "description": "The finish, free text of at most 4096 bytes: the coating or treatment with its colour or\ngrade (\"powder coat, RAL 9005, matt\", \"zinc plate, clear\", \"#4 brushed\"). It is shown in a\ndrawing's title block and parts list and in bills of materials. Empty text or null removes it.",
  "type": [
    "string",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
