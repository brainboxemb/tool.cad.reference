{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sheet.flat_pattern — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-sheet.flat_pattern.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sheet.flat_pattern.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/slits ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/slits `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "The cuts with no width, each from its start to its end: a tear relief's, where the stretches of a\nsplit edge part, and along the sides of a flange that fills its hole's edge. They aren't in the\noutline. Left out when there are none.",
  "items": {
    "items": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "maxItems": 2,
    "minItems": 2,
    "type": "array"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
