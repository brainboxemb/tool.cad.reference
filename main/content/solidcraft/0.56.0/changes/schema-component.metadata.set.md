{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "component.metadata.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-component.metadata.set.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/component.metadata.set.md)

[Current command](../commands/component.metadata.set.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/part_number_expression ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/part_number_expression `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "A text expression the part number follows as parameters change, as a sketch text's words\n(`'STRIP-' + number(k, 0)`, or a text parameter's name). Empty text or null removes it and\nkeeps the part number; a `part_number` given as text ends it.",
  "type": [
    "string",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
