{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "parts.library — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-parts.library.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/parts.library.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | ` "family? → families (name, standard, system: metric\|inch, sizes, lengths) and, with family, each size's dimensions (mm)" ` | ` "family? → families (name, standard, system: metric\|inch, sizes, lengths) and, with family, each size's dimensions (mm); fine_pitches: the pitches a size also comes in, written into size (M10x1)" ` |

Native metadata comparison only; runtime compatibility is not verified.
