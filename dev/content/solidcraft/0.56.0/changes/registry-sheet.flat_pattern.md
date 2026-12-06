{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sheet.flat_pattern — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-sheet.flat_pattern.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sheet.flat_pattern.md)

[Current command](../commands/sheet.flat_pattern.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"body?, summary?: bool (default false; replace outline and cutout point lists with compact shapes) → flat size, outline loops and cut-outs (flat coordinates, as point lists), cutout_shapes (the same cut-outs exactly, in the same order: {circle: {center, radius}} for a round hole, else {segments: [{line: [a, b]} | {arc: {center, radius, start_deg, sweep_deg}} | {polyline: [...]}]}), pockets (with their own cutout_shapes), bend lines and the bend table"
```

**0.56.0**

```json
"body?, summary?: bool (default false; replace outline and cutout point lists with compact shapes) → flat size (flat_size_mm), blank's own length × width (blank_size_mm), counter-clockwise turn in degrees to bring the blank's length horizontal (blank_angle_deg, kept to 0.01°), how its axes were chosen (blank_axes: bends|min_area), outline loops and cut-outs (flat coordinates, as point lists), cutout_shapes (the same cut-outs exactly, in the same order: {circle: {center, radius}} for a round hole, else {segments: [{line: [a, b]} | {arc: {center, radius, start_deg, sweep_deg}} | {polyline: [...]}]}), pockets (with their own cutout_shapes), bend lines and the bend table"
```

Native metadata comparison only; runtime compatibility is not verified.
