{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "timeline.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-timeline.inspect.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/timeline.inspect.md)

[Current command](../commands/timeline.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/ErrorCodeReply/properties/class ` | See value pair 1 | See value pair 1 |
| ` /$defs/ErrorCodeReply/required ` | ` ["call", "kind", "operation"] ` | ` ["call", "kind", "operation", "class"] ` |

#### Value pair 1: ` /$defs/ErrorCodeReply/properties/class `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "The kernel's class of the error: `refusal` (a fact of the geometry: change the input),\n`defect` (the kernel's fault), `port_failure` (a part of the kernel not ported, or a\npreparation it needs), or `unclassed` (none of them, and every failure of kind 0).",
  "type": "string"
}
```

Native metadata comparison only; runtime compatibility is not verified.
