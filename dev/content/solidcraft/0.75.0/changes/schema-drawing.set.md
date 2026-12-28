{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.set.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.set.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/SecondUnitParam ` | See value pair 1 | See value pair 1 |
| ` /properties/alternate_unit ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/SecondUnitParam"}, {"type": "null"}], "description": "The second unit its dimensions' lengths show (#22084), or `null` for none."} `` |
| ` /properties/dates ` | **Not present** | ` {"description": "How its revision dates show (#22084).", "enum": ["iso", "day_month_year_slash", "month_day_year_slash", "day_month_year_dot", "computer"], "type": "string"} ` |

#### Value pair 1: ` /$defs/SecondUnitParam `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "decimals": {
      "maximum": 8,
      "minimum": 0,
      "type": "integer"
    },
    "place": {
      "description": "after the first value, in brackets, or on a line under it",
      "enum": [
        "brackets",
        "below"
      ],
      "type": "string"
    },
    "unit": {
      "description": "a length unit, such as in or mm",
      "type": "string"
    }
  },
  "required": [
    "unit",
    "decimals",
    "place"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
