{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "sketch.rectangle.two_point — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-sketch.rectangle.two_point.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/sketch.rectangle.two_point.md)

[Current command](../commands/sketch.rectangle.two_point.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/equal ` | See value pair 1 | See value pair 1 |
| ` /properties/p1/description ` | `` "The opposite corner, given as `p0` is. It must differ from `p0` in both x and y." `` | `` "The opposite corner, given as `p0` is. It must differ from `p0` in both x and y, or in\nat least one coordinate when `equal` is true." `` |

#### Value pair 1: ` /properties/equal `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "default": null,
  "description": "Make the initial rectangle square and keep adjacent sides equal. Default: false.\nThe larger pointer extent sets the square size, retaining its quadrant.\nThe equality is retained with either value of `rotatable`.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
