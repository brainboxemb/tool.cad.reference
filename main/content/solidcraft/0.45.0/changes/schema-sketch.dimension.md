{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.dimension — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.dimension.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.dimension.md)

[Current command](../commands/sketch.dimension.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/constraint ` | **Not present** | ` {"description": "For a 3D sketch's dimension (#10608): its constraint id.", "type": ["string", "null"]} ` |
| ` /properties/type/description ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/type/description `

**0.43.0**

```json
"What the dimension is: `LinearDimension`, `RadialDimension`, `DiameterDimension`,\n`AngularDimension`, `ArcLengthDimension` or `LinearDiameterDimension`."
```

**0.45.0**

```json
"What the dimension is: `LinearDimension`, `RadialDimension`, `DiameterDimension`,\n`AngularDimension`, `ArcLengthDimension` or `LinearDiameterDimension`; for a 3D sketch's\ndimension (#10608), `length`, `distance`, `distance_x`, `distance_y`, `distance_z`,\n`angle` or `radius`."
```

Native metadata comparison only; runtime compatibility is not verified.
