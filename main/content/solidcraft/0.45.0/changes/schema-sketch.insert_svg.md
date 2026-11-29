{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.insert_svg — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.insert_svg.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.insert_svg.md)

[Current command](../commands/sketch.insert_svg.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/warnings ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/warnings `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "What the reading kept as drawn but warns about: each SVG curve SolidCraft's curve check\nrefuses, by its number in the drawing and its ends, so a body made from it would fail.\nLeft out when there is none.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
