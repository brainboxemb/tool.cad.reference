{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "bend_note.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-bend_note.list.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/bend_note.list.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "→ notes: [{id, component, body, face, status: ok\|lost\|ambiguous\|suppressed\|failed\|unmeasurable, why?, text? (read from the bend now), anchor?: [x,y,z], at?, plane?, hidden}]" ` | ` "→ notes: [{id, component, body, face, status: ok\|lost\|ambiguous\|suppressed\|failed\|unmeasurable, why?, text? (read from the bend now, its radius in the design's length unit), anchor?: [x,y,z], at?, plane?, hidden}]" ` |
| ` ribbon ` | **Not present** | ` [] ` |

Native metadata comparison only; runtime compatibility is not verified.
