{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.compare — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-inspect.compare.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.compare.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/max_points/description ` | ` "The most samples per body: 10 000 to 50 million (default 8 million)." ` | ` "About the most samples per body: 10 000 to 50 million (default 2 million, 8 million for a\nmesh body). On a B-rep it counts the samples that stand for an area; those of the faces'\nedges come on top." ` |

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/Deviation/properties/area_mm2/description ` | ` "The area sampled (mm²)." ` | `` "The area sampled (mm²): the sum of what the samples stand for, an estimate of the surface's\narea (`area_mm2` of `a` and `b` is the measured one)." `` |
| ` /$defs/Region/properties/area_mm2/description ` | ` "Its surface on both bodies (mm²)." ` | ` "Its surface on both bodies (mm²), estimated from the samples in it." ` |
| ` /$defs/Region/properties/measured_by/description ` | `` "`boolean` when measured on the cut, `sampled` when estimated from mesh line sampling after\na cut failure/limit, else `not measured`." `` | `` "`boolean` when measured on the cut, `sampled` when estimated along lines through the\nregion after a cut failure/limit, else `not measured`." `` |
| ` /$defs/Region/properties/resolution/description ` | ` "The lines through it the surfaces were sampled along." ` | `` "The lines through it its volume was sampled along (none, `lines: 0`, where the exact cut\nmeasured it on two B-reps)." `` |
| ` /$defs/Resolution/description ` | ` "The lines through a region the surfaces were sampled along." ` | ` "The lines through a region its volume was sampled along." ` |
| ` /$defs/Resolution/properties/skipped_lines/description ` | ` "Lines that crossed a gap in a surface and were left out." ` | ` "Lines that crossed a gap in a surface, or that a body's faces could not be crossed along,\nand were left out." ` |
| ` /$defs/Sampling/properties/chord_mm ` | ` {"description": "How closely the meshes follow the surfaces (mm): a quarter of the tolerance.", "format": "double", "type": "number"} ` | **Not present** |
| ` /$defs/Sampling/properties/points_a ` | **Not present** | ` {"description": "How many points of each surface were read: of a B-rep's exact faces, or of a mesh body's\nown triangles.", "format": "uint", "minimum": 0, "type": "integer"} ` |
| ` /$defs/Sampling/properties/points_b ` | **Not present** | ` {"format": "uint", "minimum": 0, "type": "integer"} ` |
| ` /$defs/Sampling/properties/triangles_a ` | ` {"format": "uint", "minimum": 0, "type": "integer"} ` | **Not present** |
| ` /$defs/Sampling/properties/triangles_b ` | ` {"format": "uint", "minimum": 0, "type": "integer"} ` | **Not present** |
| ` /$defs/Sampling/required ` | ` ["spacing_mm", "chord_mm", "triangles_a", "triangles_b"] ` | ` ["spacing_mm", "points_a", "points_b"] ` |
| ` /properties/warnings/description ` | See value pair 13 | See value pair 13 |

#### Value pair 13: ` /properties/warnings/description `

**0.77.0**

```json
"What makes the comparison less certain: a body with faces that don't mesh (the comparison\nreads its surface without them), a cut that couldn't be made or was stopped (after 30 s or\nat its work budget), a body that encloses no volume."
```

**0.79.0**

```json
"What makes the comparison less certain: a body with faces that couldn't be read (the\ncomparison reads its surface without them), points that couldn't be measured or whose side the\nkernel couldn't tell, a cut that couldn't be made or was stopped (after 30 s or at its work\nbudget), a body that encloses no volume."
```

Native metadata comparison only; runtime compatibility is not verified.
