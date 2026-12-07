{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "canvas.to_sketch — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-canvas.to_sketch.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/canvas.to_sketch.md)

[Current command](../commands/canvas.to_sketch.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/resolution ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/resolution `

**0.56.0**

Not present.

**0.57.0**

```json
{
  "default": null,
  "description": "Longest working side in pixels, 1 to 40000000. Default: 512. A smaller source is\nnever enlarged. Larger values preserve finer details but use more time and memory.",
  "format": "uint32",
  "maximum": 40000000,
  "minimum": 1,
  "type": [
    "integer",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
