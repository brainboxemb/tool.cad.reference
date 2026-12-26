{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.gdt.choices — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.gdt.choices.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.gdt.choices.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"pick: surface (an edge or a face) | size (a size dimension); characteristic → the drawing's standard, each characteristic with why_not when the pick or standard refuses it, the options (diameter, material, projected, datums) with why_not, needs_datum, the datum letters on the drawing and the next free one. Read-only."
```

**0.73.0**

```json
"pick: surface (an edge or a face) | diameter (a cylinder's or a circular edge's diameter dimension, which also takes runout, of the surface it measures) | size (any other size dimension); characteristic → the drawing's standard, each characteristic with why_not when the pick or standard refuses it, the options (diameter, material, projected, datums) with why_not, needs_datum, the datum letters on the drawing and the next free one. Read-only."
```

Native metadata comparison only; runtime compatibility is not verified.
