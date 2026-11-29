{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "surface.revolve — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-surface.revolve.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/surface.revolve.md)

[Current command](../commands/surface.revolve.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/faced ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/faced `

**0.48.1**

Not present.

**0.49.0**

```json
{
  "default": null,
  "description": "Each face faces the side Surface Extrude's would: the curve's direction crossed with the\nsketch normal, so out of a profile. Default: true. False builds each face along its\nsurface's own normal, as surface revolves saved before it keep.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
