{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "inspect.compare — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-inspect.compare.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/inspect.compare.md)

[Current command](../commands/inspect.compare.md)

## Registry fields

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` state ` | **Not present** | ` {"checked": null, "pressed": false} ` |

#### Value pair 1: ` params `

**0.56.0**

```json
"a, b: body names (default: the two selected bodies, or the design's only two), in world placement; tolerance?: mm (0.001 to 10, default 0.01): surfaces closer than this agree; spacing?: mm (default 0.5): the largest piece of a face sampled as one point, coarser for a body that would need more than max_points? (default 8 million, up to 50 million) samples; max_regions? (default 50); color?: true | {only_in_a?, only_in_b?: \"#rrggbb\"} (colours the faces that hold a region, red where only a has material and green where only b has: the faces mostly beyond the tolerance, else the one with the largest share; an undo step); measure_regions?: (default true) false skips the exact cuts a − b and b − a, so the regions' volumes and centres are not measured, for bodies whose cuts would be long (each cut is stopped after 30 s or at its work budget) → a, b: volume_mm3, area_mm2, center_of_mass, bbox; difference: b − a; deviation: a_to_b, b_to_a (max_mm, mean_mm, at, area_beyond_mm2); regions, largest first: side (only_in_a | only_in_b), volume_mm3, center and bbox (measured_by: \"boolean\": exact, the pieces of a − b or b − a there, measured as inspect.measure does; \"not measured\": the cut could not be made, was stopped after 30 s or at its work budget (bodies whose surfaces lie almost on each other), or was not asked for, so volume_mm3 and center are null and not_measured says why, never an estimate), area_mm2, max_deviation_mm, at, faces_a, faces_b (face indices, as model.faces lists them); identical; verdict; warnings (a body whose surface does not enclose what it measures, lines left out, a cut that could not be made or was stopped). The regions are found from the two surfaces, so near-identical bodies compare too"
```

**0.57.0**

```json
"a, b: body names (default: the two selected bodies, or the design's only two), in world placement; tolerance?: mm (0.001 to 10, default 0.01): surfaces closer than this agree; spacing?: mm (default 0.5): the largest piece of a face sampled as one point, coarser for a body that would need more than max_points? (default 8 million, up to 50 million) samples; max_regions? (default 50); color?: true | {only_in_a?, only_in_b?: \"#rrggbb\"} (colours the faces that hold a region, red where only a has material and green where only b has: the faces mostly beyond the tolerance, else the one with the largest share; an undo step); measure_regions?: (default true) false skips the exact cuts a − b and b − a, so the regions' volumes and centres are not measured, for bodies whose cuts would be long (each cut is stopped after 30 s or at its work budget) → a, b: volume_mm3, area_mm2, center_of_mass, bbox; difference: b − a; deviation: a_to_b, b_to_a (max_mm, mean_mm, at, area_beyond_mm2); regions, largest first: side (only_in_a | only_in_b), volume_mm3, center and bbox (measured_by: \"boolean\": exact, the pieces of a − b or b − a there, measured as inspect.measure does; \"sampled\": estimated from mesh line sampling when the cut failed, timed out, or hit its work budget; \"not measured\": the cut was cancelled, was not asked for, a body encloses no volume, or no volume could be measured, so volume_mm3 and center are null and not_measured says why), area_mm2, max_deviation_mm, at, faces_a, faces_b (face indices, as model.faces lists them); identical; verdict; warnings (a body whose surface does not enclose what it measures, lines left out, a cut that could not be made or was stopped). The regions are found from the two surfaces, so near-identical bodies compare too"
```

Native metadata comparison only; runtime compatibility is not verified.
