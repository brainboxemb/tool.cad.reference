{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "drawing.hole_callout — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-drawing.hole_callout.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/drawing.hole_callout.md)

[Current command](../commands/drawing.hole_callout.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/CountPlaceParam ` | See value pair 1 | See value pair 1 |
| ` /properties/count ` | **Not present** | `` {"$ref": "#/$defs/CountPlaceParam", "description": "Where the count of holes alike goes: `before` (the default, `2× Ø6 THRU`) or `after`\n(`Ø6 THRU (x2)`)."} `` |

#### Value pair 1: ` /$defs/CountPlaceParam `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "Where a hole callout writes its count of holes alike, when more than one.",
  "oneOf": [
    {
      "const": "before",
      "description": "Before its first line: `2× Ø6 THRU`.",
      "type": "string"
    },
    {
      "const": "after",
      "description": "After its first line: `Ø6 THRU (x2)`.",
      "type": "string"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
