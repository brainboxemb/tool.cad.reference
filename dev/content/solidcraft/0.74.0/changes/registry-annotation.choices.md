{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "annotation.choices — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/registry-annotation.choices.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.choices.md)

## Registry fields

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.73.0**

```json
"component?: id; pick: surface (a face or an edge) | size (a size dimension); characteristic → as drawing.gdt.choices: the component's standard, each characteristic with why_not, the options with why_not, needs_datum, the component's datum letters and the next free one. Read-only."
```

**0.74.0**

```json
"component?: id; pick: surface (a face or an edge) | size (a size dimension); characteristic → as drawing.gdt.choices: the component's standard, each characteristic with why_not, the options with why_not, needs_datum, the component's datum letters and the next free one. Or, in place of pick, plane: id; controls (as annotation.frame.add); datums?: [{letters}], in the frame's order (default: whichever of the component's fits) → the same for the picked face, edge or dimension itself, read off the exact model: shape (flat_face|cylinder_face|cone_face|sphere_face|torus_face|freeform_face|straight_edge|round_edge|diameter|width|unknown), and on a choice that doesn't fit it why_not and rule (shape_mismatch|self_datum|angle_mismatch|no_datum_axis|zone_shape, as annotation.check names them), or unchecked: why that can't be told. annotation.frame.add still accepts a choice a rule objects to; it refuses only a why_not without a rule. Read-only."
```

Native metadata comparison only; runtime compatibility is not verified.
