{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.thickness — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-inspect.thickness.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.thickness.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Check", "in_menu": true, "label": "Thickness Analysis", "tab": "Inspect"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"min?: the thinnest wall wanted, a length (default 1 mm), shown yellow and thinner yellow too; max?: the thickest wall wanted, a length (default none), shown navy and thicker navy too (without it, navy starts at twice `min`), through tan between them; a limit given as an expression follows the parameters it names; clear?: true turns the analysis off. Each shown solid body is shaded by the thickness of material behind its faces: from points of its display mesh into the body along the face's inward normal to the face across, measured on the exact faces. The work is bounded (about a second on ordinary parts): on a large or filleted body the points measured are spread over every face and each face is coloured from its own, and `not_measured` says how many were left. In the desktop app the bodies are measured beside the window (Esc stops it) and `measuring` names those not done yet; run it again for their numbers. → for each body, how many points were measured, the thinnest and thickest of them ({thickness, point, face}) and how many are thinner than `min` (and thicker than `max`); the thinnest place of all, with its body; and, past 64 shown bodies, the ones left out"
```

**0.73.0**

```json
"min?: the thinnest wall wanted, a length (default 1 mm); points thinner than `min` are clipped to hatched black; max?: the thickest wall wanted, a length (default none; without it, dark blue starts at twice `min` and thicker points are not clipped); when given, points thicker than `max` are clipped to hatched white; method?: `ray` (default, inward normal to opposite face) or `ball` (largest inscribed sphere diameter, for thick spots at junctions and corners); focus?: true draws in-range points in the body's own shading and highlights only clipped out-of-range regions (default false); edge_margin?: a length (default 0) leaving out points within that distance of a sharp convex edge (counted in `near_edge`, not `below_min`, and drawn in the body's own colour); places?: 1 to 256, lists the thin places (`thin_places` of each body: the thinnest point of every face that has points under `min`, with its face name and count, thinnest first; default none); limits given as expressions follow the parameters they name; clear?: true turns the analysis off. Measured on the exact faces within a bounded amount of work (in the desktop app, beside the window; Esc stops it). → complete (false: some points or bodies were not checked, so below_min 0 is no pass; incomplete says which), method, for each body measured/unmeasured/near_edge counts, thinnest and thickest ({thickness, point, face, center? in ball mode}), below_min/above_max counts (null when none were measured), overall thinnest and thickest places, and left_out"
```

Native metadata comparison only; runtime compatibility is not verified.
