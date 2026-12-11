{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "assembly.constraint.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-assembly.constraint.create.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Previous command](../../0.57.0/commands/assembly.constraint.create.md)

[Current command](../commands/assembly.constraint.create.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/marker ` | **Not present** | `` {"description": "The Capture Position marker that recorded the move the joint made, which the joint holds\nfrom. Left out when the joint moved nothing or `capture` was false.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
