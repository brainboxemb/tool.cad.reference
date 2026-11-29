{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.polygon.circumscribed — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.polygon.circumscribed.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.polygon.circumscribed.md)

[Current command](../commands/sketch.polygon.circumscribed.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/LengthExpr ` | See value pair 1 | See value pair 1 |
| ` /properties/diameter/anyOf ` | **Not present** | ` [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}] ` |
| ` /properties/diameter/description ` | `` "Twice the distance from the centre to the middle of each side (the width across flats), in\nmm. Used when `radius` is not." `` | `` "Twice the distance from the centre to the middle of each side (the width across flats), in\nmm, as `radius` is given. Used when `radius` is not." `` |
| ` /properties/diameter/type ` | ` ["number", "null"] ` | **Not present** |
| ` /properties/radius/anyOf ` | **Not present** | ` [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}] ` |
| ` /properties/radius/description ` | See value pair 6 | See value pair 6 |
| ` /properties/radius/type ` | ` ["number", "null"] ` | **Not present** |
| ` /properties/sides/anyOf ` | **Not present** | ` [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}] ` |
| ` /properties/sides/description ` | ` "The number of sides: a whole number from 3 to 200. Default: 6." ` | ` "The number of sides: a whole number from 3 to 200, or an expression over the design's\nparameters that comes to one. It is read when the polygon is drawn and does not follow a\nlater change of the parameter. Default: 6." ` |
| ` /properties/sides/type ` | ` ["number", "null"] ` | **Not present** |

#### Value pair 1: ` /$defs/LengthExpr `

**0.45.0**

Not present.

**0.48.1**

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

#### Value pair 6: ` /properties/radius/description `

**0.45.0**

```json
"The distance from the centre to the middle of each side, in mm. Positive. Wins over\n`diameter`. Give one of the two."
```

**0.48.1**

```json
"The distance from the centre to the middle of each side, in mm: a number, or an\nexpression over the design's parameters, which makes the size a dimension driven by them\nso the polygon follows them. Positive. Wins over `diameter`. Give one of the two."
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/Created/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
