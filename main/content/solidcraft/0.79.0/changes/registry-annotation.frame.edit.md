{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.frame.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-annotation.frame.edit.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.frame.edit.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"frame: id; set: {controls?, at?, characteristic?, tolerance_mm?, diameter?, material?, projected_height_mm? (0 removes it), datums?}; dry_run? → what changed. The frame after the change keeps the add rules. One undo step if changed."
```

**0.79.0**

```json
"frame: id; set: {controls?, at?, characteristic?, tolerance_mm?, diameter?, material?, projected_height_mm? (0 removes it), datums?, filters? ([] removes them)}; dry_run? → what changed. The frame after the change keeps the add rules. One undo step if changed."
```

Native metadata comparison only; runtime compatibility is not verified.
