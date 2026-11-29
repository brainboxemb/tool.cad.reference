{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "solid.fillet — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-solid.fillet.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/solid.fillet.md)

[Current command](../commands/solid.fillet.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/edge_radii ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/edge_radii `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "Each picked edge's own radius, one per edge in the order of `edges`, all rounded in one\nfillet (`radius` is then the nominal one, usually the first). Takes a constant, exact, rolling-corner,\nmitred round with `tangent_chain: false`.",
  "items": {
    "$ref": "#/$defs/LengthExpr"
  },
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
