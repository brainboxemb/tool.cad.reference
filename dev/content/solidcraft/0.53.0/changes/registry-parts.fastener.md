{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "parts.fastener — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-parts.fastener.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/parts.fastener.md)

[Current command](../commands/parts.fastener.md)

## Registry fields

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.52.0**

```json
"the Insert Part dialog's command (same as parts.insert): family, size, length?, at?|point?+direction? (from the shank's tip toward the head), flip?, name?, material?"
```

**0.53.0**

```json
"the Insert Part dialog's command (same as parts.insert): family, size, length?, at?|point?+direction? (from the shank's tip toward the head), flip?, name?, material?, auto_length? (length from the hole's stack), min_engagement_d?, washer_thickness_mm?, through_bolt?"
```

Native metadata comparison only; runtime compatibility is not verified.
