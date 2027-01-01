{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.gdt.frame.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-drawing.gdt.frame.add.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.gdt.frame.add.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/DatumRefParam/properties/material/default ` | **Not present** | ` null ` |
| ` /properties/material/default ` | **Not present** | ` null ` |
| ` /properties/tolerance_text ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /properties/tolerance_text `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "default": null,
  "description": "Words or a mark right after the number, such as TBD: at most 24 capital letters, digits,\nspaces and . , - / ( ) *, starting with a letter, a bracket or *. The standard's checks don't read it.",
  "type": [
    "string",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
