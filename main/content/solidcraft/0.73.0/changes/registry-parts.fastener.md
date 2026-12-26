{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parts.fastener — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-parts.fastener.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/parts.fastener.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Library", "in_menu": false, "label": "Fastener", "tab": "Insert"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"the Insert Part dialog's command (same as parts.insert): family, size, length?, at?|picks?|point?+direction? (from the shank's tip toward the head), flip?, name?, material?, auto_length? (length from the hole's stack), min_engagement_d?, washer_thickness_mm?, through_bolt?"
```

**0.73.0**

```json
"the Insert Part dialog's command (same as parts.insert): family, size? (default with at or picks: the size the first hole was made for), length?, at?|picks?|point?+direction? (from the shank's tip toward the head)|placements? (many free poses, no joints), parent?, flip?, name?, material?, auto_length? (length from the hole's stack), min_engagement_d?, washer_thickness_mm?, through_bolt?"
```

Native metadata comparison only; runtime compatibility is not verified.
