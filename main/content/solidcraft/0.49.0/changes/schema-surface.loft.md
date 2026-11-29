{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "surface.loft — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-surface.loft.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/surface.loft.md)

[Current command](../commands/surface.loft.md)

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
  "description": "Through planar sketch sections, the walls face out of the region closed sections bound,\nas `solid.loft`'s faces do, and along an open section's direction crossed with its sketch\nnormal, as `surface.extrude`'s. Default: true. False keeps each wall along its skinned\nsurface's normal, as surface lofts saved before it build.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
