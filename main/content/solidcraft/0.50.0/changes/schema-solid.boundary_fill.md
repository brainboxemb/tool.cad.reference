{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "solid.boundary_fill — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-solid.boundary_fill.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/solid.boundary_fill.md)

[Current command](../commands/solid.boundary_fill.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/planes ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/planes `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "anyOf": [
    {
      "type": "string"
    },
    {
      "items": {
        "type": "string"
      },
      "maxItems": 64,
      "minItems": 0,
      "type": "array"
    }
  ],
  "description": "Planes that also bound the cells, by name: an origin plane (XY, XZ, YZ) or a construction plane. A plane cuts space like an infinite plane, so it can close an open end of a tool body; a cell lies on the side of each plane its point is on. Up to 64 with the tools."
}
```

Native metadata comparison only; runtime compatibility is not verified.
