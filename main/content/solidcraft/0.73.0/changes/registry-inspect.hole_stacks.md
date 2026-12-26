{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.hole_stacks — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-inspect.hole_stacks.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.hole_stacks.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"bodies?: [names] (default all but standard parts); diameters?: [[min, max]] (mm; holes and slot widths in any range); slots?: bool (default true: obround slots count); touching?: mm (largest gap between layers, default 0.05); axis_tolerance?: mm (largest offset between hole axes, default 0.1) → stacks: [{axis (unit, from the start into the stack: −z for a vertical stack), start, end: [x,y,z] on the axis, grip_mm, layers: [{body, d_mm, t: [t0, t1] (mm from start), slot?: {length_mm, along}}]}] (two or more bodies each); lone: [{body, d_mm, at, axis, depth_mm, slot?}] (holes in no stack). Standard parts' bodies count only when named in `bodies`"
```

**0.73.0**

```json
"bodies?: [names] (default all but standard parts); diameters?: [[min, max]] (mm; holes and slot widths in any range); slots?: bool (default true: obround slots count); touching?: mm (largest gap between layers, default 0.05); axis_tolerance?: mm (largest offset between hole axes, default 0.1) → stacks: [{axis (unit, from the start into the stack: −z for a vertical stack), start, end: [x,y,z] on the axis, grip_mm, layers: [{body, d_mm, t: [t0, t1] (mm from start), slot?: {length_mm, along}}]}] (two or more bodies each); lone: [{body, d_mm, at, axis, depth_mm, slot?}] (holes in no stack); unchecked: [{body, reason}] (mesh bodies: no exact faces to read holes from). Standard parts' bodies count only when named in `bodies`"
```

Native metadata comparison only; runtime compatibility is not verified.
