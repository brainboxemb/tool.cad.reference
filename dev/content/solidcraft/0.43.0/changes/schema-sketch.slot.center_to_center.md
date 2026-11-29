{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "sketch.slot.center_to_center — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-sketch.slot.center_to_center.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/sketch.slot.center_to_center.md)

[Current command](../commands/sketch.slot.center_to_center.md)

## Input: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /$defs/LengthExpr ` | See value pair 1 | See value pair 1 |
| ` /$defs/SlotWidth ` | ` {"description": "The slot's width in mm: the distance between its two straight sides, and the diameter of its round ends. Positive.", "exclusiveMaximum": 1000000000.0, "exclusiveMinimum": 0, "type": "number"} ` | **Not present** |
| ` /properties/width/$ref ` | ` "#/$defs/SlotWidth" ` | ` "#/$defs/LengthExpr" ` |
| ` /properties/width/description ` | ` "The width of the slot, in mm." ` | ` "The width of the slot, in mm: a number, or an expression over the design's parameters,\nwhich makes the width a dimension driven by them. Positive." ` |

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
