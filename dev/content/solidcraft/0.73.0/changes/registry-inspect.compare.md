{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.compare — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-inspect.compare.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.compare.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Check", "in_menu": true, "label": "Compare Bodies", "tab": "Inspect"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"a, b: body names (default: the two selected bodies, or the design's only two), in world placement; tolerance?: mm (0.001 to 10, default 0.01): surfaces closer than this agree; spacing?: mm (default 0.5): the largest piece of a face sampled as one point, coarser for a body that would need more than max_points? (default 8 million, up to 50 million) samples; max_regions? (default 50); color?: true | {only_in_a?, only_in_b?: \"#rrggbb\"} (colours the faces that hold a region, red where only a has material and green where only b has: the faces mostly beyond the tolerance, else the one with the largest share; an undo step); measure_regions?: (default true) false skips the exact cuts a − b and b − a, so the regions' volumes and centres are not measured, for bodies whose cuts would be long (each cut is stopped after 30 s or at its work budget) → a, b: volume_mm3, area_mm2, center_of_mass, bbox; difference: b − a; deviation: a_to_b, b_to_a (max_mm, mean_mm, at, area_beyond_mm2); regions, largest first: side (only_in_a | only_in_b), volume_mm3, center and bbox (measured_by: \"boolean\": exact, the pieces of a − b or b − a there, measured as inspect.measure does; \"sampled\": estimated from mesh line sampling when the cut failed, timed out, or hit its work budget; \"not measured\": the cut was cancelled, was not asked for, a body encloses no volume, or no volume could be measured, so volume_mm3 and center are null and not_measured says why), area_mm2, max_deviation_mm, at, faces_a, faces_b (face indices, as model.faces lists them); identical; verdict; warnings (a body whose surface does not enclose what it measures, lines left out, a cut that could not be made or was stopped). The regions are found from the two surfaces, so near-identical bodies compare too"
```

**0.73.0**

```json
"a, b: body names (default: the two selected bodies, or the design's only two), in world placement; tolerance?: mm (0.001 to 10, default 0.01): surfaces closer than this agree; spacing?: mm (0.01 to 1000, default 0.5): the largest piece of a face sampled as one point, coarser for a body that would need more than max_points? (10 000 to 50 million, default 8 million) samples; max_regions? (1 to 1000, default 50): the most regions listed and measured, chosen by the volume their surfaces suggest; the rest are counted in unlisted_regions; color?: true | {only_in_a?, only_in_b?: \"#rrggbb\"} (colours the faces that hold a region, red where only a has material and green where only b has: the faces mostly beyond the tolerance, else the one with the largest share; an undo step); measure_regions?: (default true) false skips the exact cuts a − b and b − a, so the regions' volumes and centres are not measured, for bodies whose cuts would be long (each cut is stopped after 30 s or at its work budget) → a, b: volume_mm3, area_mm2, center_of_mass, bbox; difference: b − a; tolerance_mm: the tolerance used; deviation: a_to_b, b_to_a (max_mm, mean_mm, at, area_beyond_mm2, area_mm2 sampled, points: how many samples), max_mm: the larger maximum; regions, largest first: index (from 1), side (only_in_a | only_in_b), material_of (the body that has the material), volume_mm3, center and bbox (measured_by: \"boolean\": exact, the pieces of a − b or b − a there, measured as inspect.measure does; \"sampled\": estimated from mesh line sampling when the cut failed, timed out, or hit its work budget; \"not measured\": the cut was cancelled, was not asked for, a body encloses no volume, or no volume could be measured, so volume_mm3 and center are null and not_measured says why), area_mm2 (area_a_mm2 on a plus area_b_mm2 on b), max_deviation_mm, at, faces_a, faces_b (face indices, as model.faces lists them), resolution (along, line_spacing_mm, lines, skipped_lines: the lines the surfaces were sampled along); only_in_a, only_in_b: regions (how many listed regions are on that side) and volume_mm3 (their volume together, null when one of them is not measured); unlisted_regions: the regions past max_regions, counted but not measured; identical: true only with no region listed or unlisted; verdict, which adds \"(and N more, not measured)\" for unlisted regions; warnings (a body whose surface does not enclose what it measures, lines left out, a cut that could not be made or was stopped); sampling: spacing_mm, chord_mm (a quarter of the tolerance), triangles_a, triangles_b; colored_faces, with color: how many faces were coloured. The regions are found from the two surfaces, so near-identical bodies compare too"
```

Native metadata comparison only; runtime compatibility is not verified.
