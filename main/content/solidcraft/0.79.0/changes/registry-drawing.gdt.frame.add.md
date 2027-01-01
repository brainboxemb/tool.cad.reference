{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.gdt.frame.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.gdt.frame.add.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.gdt.frame.add.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); controls; at: [x, y] the frame's lower-left corner, paper mm from the view's centre; characteristic: straightness|flatness|roundness|cylindricity|line_profile|surface_profile|parallelism|perpendicularity|angularity|position|concentricity|symmetry|circular_runout|total_runout; tolerance_mm; diameter?: bool; material?: none|maximum|least; projected_height_mm?; datums?: [{letters, material?}] primary to tertiary, letters of the drawing's datum features; dry_run? → what drawing.gdt.frame.inspect answers for it, its layout on the sheet included. The drawing's standard (drawing.gdt.standard) and the pick decide what is allowed (drawing.gdt.choices): an edge or a face is a surface, a size dimension a feature of size; for position or concentricity, a rim (edge) or the wall (face) of a whole round hole or boss is its axis, a feature of size too, saved as controls {axis: {edge|face}}. One undo step."
```

**0.79.0**

```json
"view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); controls; at: [x, y] the frame's lower-left corner, paper mm from the view's centre; characteristic: straightness|flatness|roundness|cylindricity|line_profile|surface_profile|parallelism|perpendicularity|angularity|position|concentricity|symmetry|circular_runout|total_runout; tolerance_mm; tolerance_text?: words or a mark right after the number, such as TBD (at most 24 capital letters, digits, spaces and . , - / ( ) *, starting with a letter, a bracket or *; the standard's checks don't read it); diameter?: bool; material?: none|maximum|least; projected_height_mm?; datums?: [{letters, material?}] primary to tertiary, letters of the drawing's datum features; dry_run? → what drawing.gdt.frame.inspect answers for it, its layout on the sheet included. The drawing's standard (drawing.gdt.standard) and the pick decide what is allowed (drawing.gdt.choices): an edge or a face is a surface, a size dimension a feature of size; for position or concentricity, a rim (edge) or the wall (face) of a whole round hole or boss is its axis, a feature of size too, saved as controls {axis: {edge|face}}. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
