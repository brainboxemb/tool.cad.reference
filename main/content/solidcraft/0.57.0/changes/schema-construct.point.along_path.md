{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "construct.point.along_path — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-construct.point.along_path.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/construct.point.along_path.md)

[Current command](../commands/construct.point.along_path.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/chain ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/chain `

**0.56.0**

Not present.

**0.57.0**

```json
{
  "description": "Whether an edge path brings the edges that continue it tangentially, so `t` runs along\nthe whole chain (the edges Fillet's Tangent chain takes). A sketch curve path ignores it.\nDefault: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/component ` | **Not present** | `` {"description": "The component an extrude made with `operation: new_component`. Left out otherwise.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
