{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sketch.dimension — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-sketch.dimension.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/sketch.dimension.md)

[Current command](../commands/sketch.dimension.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/driven/description ` | ` "True to place a driven (reference) dimension: it measures, has no parameter and does not\nconstrain. Default: false." ` | `` "True to place a driven (reference) dimension: it measures and does not constrain. With\n`name`, exposes its measured value as a read-only parameter (#14426). Default: false." `` |
| ` /properties/name ` | **Not present** | `` {"description": "Optional read-only parameter name for a driven dimension (e.g. `\"diag\"`, #14426): exposes\nits measured value to downstream features, sketches and expressions.", "type": "string"} `` |

Native metadata comparison only; runtime compatibility is not verified.
