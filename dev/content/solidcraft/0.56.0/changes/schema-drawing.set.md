{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.set.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/drawing.set.md)

[Current command](../commands/drawing.set.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/fraction_denominator ` | **Not present** | `` {"description": "For `fractional_inch`: 2, 4, 8, 16, 32 or 64, the fraction a length is rounded to.", "format": "uint8", "maximum": 255, "minimum": 0, "type": "integer"} `` |
| ` /properties/length_format ` | **Not present** | `` {"description": "How a dimension writes its length: `decimal`, or `fractional_inch` (where the unit is the inch).", "type": "string"} `` |

Native metadata comparison only; runtime compatibility is not verified.
