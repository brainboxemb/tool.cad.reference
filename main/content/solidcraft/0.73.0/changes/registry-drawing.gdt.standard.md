{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.gdt.standard — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.gdt.standard.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.gdt.standard.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"standard: iso|asme → the drawing's GD&T standard, saved with it, and needs_attention: frames it refuses (concentricity and symmetry are ISO only). Unset, a drawing on an ISO 216 A-size first sheet reads as ISO, any other as ASME. One undo step if changed."
```

**0.73.0**

```json
"standard: iso|asme → the drawing's GD&T standard, saved with it, and needs_attention: frames it refuses (concentricity and symmetry are ISO only). Unset, a drawing on an ISO 216 A-size first sheet reads as ISO, any other as ASME; once it has a dimension, a frame or a datum it keeps the one it reads in when its paper changes. One undo step if changed."
```

Native metadata comparison only; runtime compatibility is not verified.
