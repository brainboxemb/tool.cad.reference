{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sketch.rectangle.two_point — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-sketch.rectangle.two_point.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/sketch.rectangle.two_point.md)

[Current command](../commands/sketch.rectangle.two_point.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/rotatable ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/rotatable `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "default": null,
  "description": "Hold the sides parallel and perpendicular, with only the bottom side horizontal, so that\ndeleting that one constraint lets the rectangle turn (#21467). Default: false, each side\nheld horizontal or vertical.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
