{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.frame.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-annotation.frame.add.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.frame.add.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"plane: id; controls: {face: a face} | {edge: an edge, along?: 0..1} | {dimension: a size dimension's constraint id on the plane}; at: [x, y] the frame's lower-left corner, mm on the plane; characteristic; tolerance_mm; diameter?; material?: none|maximum|least; projected_height_mm?; datums?: [{letters, material?}] letters of the component's datum features; dry_run? → the frame, its text, references and status. As drawing.gdt.frame.add: the component's standard (annotation.standard) and the pick decide what is allowed (annotation.choices). One undo step."
```

**0.79.0**

```json
"plane: id; controls: {face: a face} | {edge: an edge, along?: 0..1} | {dimension: a size dimension's constraint id on the plane}; at: [x, y] the frame's lower-left corner, mm on the plane; characteristic; tolerance_mm; diameter?; material?: none|maximum|least; projected_height_mm?; datums?: [{letters, material?}] letters of the component's datum features; filters?: [{kind: gaussian, owner: feature|tolerance, parameters: [{mm: length}|{um: length}|{count: integer}]}] cut-off length first, for flatness on a face; dry_run? → the frame, its text, references and status. As drawing.gdt.frame.add: the component's standard (annotation.standard) and the pick decide what is allowed (annotation.choices). One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
