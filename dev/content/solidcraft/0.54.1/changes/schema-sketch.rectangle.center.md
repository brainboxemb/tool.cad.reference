{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "sketch.rectangle.center — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-sketch.rectangle.center.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/sketch.rectangle.center.md)

[Current command](../commands/sketch.rectangle.center.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/corner/description ` | `` "One corner, in any quadrant round the centre, given as `center` is. It must differ from\n`center` in both x and y." `` | `` "One corner, in any quadrant round the centre, given as `center` is. It must differ from\n`center` in both x and y, or in at least one coordinate when `equal` is true." `` |
| ` /properties/equal ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/equal `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "default": null,
  "description": "Make the initial rectangle square and keep adjacent sides equal. Default: false.\nThe larger center-to-corner offset sets half the side length, retaining its quadrant.\nThe equality is retained with either value of `rotatable`.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
