{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.gdt.datum.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.gdt.datum.add.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.gdt.datum.add.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"view: id; controls; at: [x, y] the middle of the box's lower side, paper mm from the view's centre; letters?: one or two capitals without I, O and Q, not already used (default: the next free letter); dry_run? → the datum feature. One undo step."
```

**0.73.0**

```json
"view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); controls; at: [x, y] the middle of the box's lower side, paper mm from the view's centre; letters?: one or two capitals without I, O and Q, not already used (default: the next free letter); dry_run? → the datum feature. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
