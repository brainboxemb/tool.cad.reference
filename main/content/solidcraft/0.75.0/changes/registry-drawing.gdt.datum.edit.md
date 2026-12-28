{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.gdt.datum.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.gdt.datum.edit.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.gdt.datum.edit.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"datum: id; set: {controls?, at?, letters?}; dry_run? → what changed, and needs_attention: the frames that name its old letters, which no datum feature has now. Frames are never changed by it. One undo step if changed."
```

**0.75.0**

```json
"datum: id; set: {controls?, at?, letters?}; dry_run? → what changed, its layout after the change (drawing.gdt.datum.inspect), and needs_attention: the frames that name its old letters, which no datum feature has now. Frames are never changed by it. One undo step if changed."
```

Native metadata comparison only; runtime compatibility is not verified.
