{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "sketch.slot.arc_three_point — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-sketch.slot.arc_three_point.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/sketch.slot.arc_three_point.md)

[Current command](../commands/sketch.slot.arc_three_point.md)

## Input: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /$defs/LengthExpr ` | See value pair 1 | See value pair 1 |
| ` /$defs/SlotWidth ` | ` {"description": "The slot's width in mm: more than 0.000000001 and below 1 000 000 000.", "exclusiveMaximum": 1000000000.0, "exclusiveMinimum": 1e-09, "type": "number"} ` | **Not present** |
| ` /properties/width/$ref ` | ` "#/$defs/SlotWidth" ` | ` "#/$defs/LengthExpr" ` |
| ` /properties/width/description ` | ` "The slot's width, in mm." ` | ` "The slot's width, in mm: a number, or an expression over the design's parameters, which\nmakes the width a dimension driven by them. Positive." ` |

#### Value pair 1: ` /$defs/LengthExpr `

**0.42.0**

Not present.

**0.43.0**

```json
{
  "anyOf": [
    {
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    },
    {
      "maxLength": 4096,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    }
  ],
  "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
}
```

Native metadata comparison only; runtime compatibility is not verified.
