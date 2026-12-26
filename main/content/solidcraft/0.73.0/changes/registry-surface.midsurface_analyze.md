{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.midsurface_analyze — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.midsurface_analyze.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.midsurface_analyze.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` icon ` | ` "surface_offset" ` | ` "surface_midsurface" ` |
| ` params ` | See value pair 2 | See value pair 2 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 2: ` params `

**0.61.0**

```json
"body; max_thickness?: expr (default: the suggestion from a first look); min_thickness?: expr (default 0); min_aspect?: number (default 5). Read-only: the proposed pairs (faces, points, thickness, thinnest, thickest, draft in degrees, area, coverage, aspect, confidence high|review, notes), the faces in no pair with their reasons (a rim of a wall is accounted for), the wall thicknesses found with a suggested max_thickness each, and what building the confident pairs leaves out"
```

**0.73.0**

```json
"body; max_thickness?: expr (default: the suggestion from a first look); min_thickness?: expr (default 0); min_aspect?: number (default 5); tolerance?: expr (freeform walls: as surface.midsurface). Read-only: the proposed pairs (faces, points, thickness, thinnest, thickest, draft in degrees, area, coverage, aspect, confidence high|review, wall flat|drafted|round|freeform, for a freeform wall exact, deviation, tolerance and its thickness field, notes), the faces in no pair with their reasons (a rim of a wall is accounted for), the wall thicknesses found with a suggested max_thickness each, and what building the confident pairs leaves out"
```

Native metadata comparison only; runtime compatibility is not verified.
