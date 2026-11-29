{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "inspect.interference — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-inspect.interference.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/inspect.interference.md)

[Current command](../commands/inspect.interference.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/PlacedUnchecked/properties/distance_mm ` | See value pair 1 | See value pair 1 |
| ` /$defs/PlacedUnchecked/properties/exact ` | **Not present** | `` {"description": "`false` when `distance_mm` was measured on the meshes; absent when measured on the exact\nfaces and edges or when `distance_mm` is absent.", "type": ["boolean", "null"]} `` |

#### Value pair 1: ` /$defs/PlacedUnchecked/properties/distance_mm `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "description": "Non-boolean minimum distance between the pair (mm), when overlap could not be worked out\nbut the boundary distance was still computable; absent for mesh bodies or when distance\ncould not be computed.",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
