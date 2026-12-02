{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "surface.midsurface — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-surface.midsurface.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/surface.midsurface.md)

[Current command](../commands/surface.midsurface.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/max_thickness/description ` | See value pair 2 | See value pair 2 |
| ` /properties/min_aspect/description ` | See value pair 3 | See value pair 3 |
| ` /properties/min_thickness/description ` | ` "The thinnest wall to pair across. Default: 0." ` | ` "The thinnest wall to pair across. A wall is taken when its thickness (a drafted wall's\nthinnest section) is no less than this less the analysis's tolerance. Default: 0." ` |

#### Value pair 1: ` /description `

**0.52.0**

```json
"Make the mid-surfaces of a thin-walled solid: for each pair of faces that face each other\nacross material (flat walls and round walls), the surface halfway between them, joined where\nwalls meet, holes through both faces carried. Without `pairs`, the pairs the analysis is sure\nof are built (see `surface.midsurface_analyze`); pairs that need a decision are left out unless\n`include_review_pairs`. The feature stores the pairs chosen, including a chosen round pair that\nis not built yet (its `warning` names it on every rebuild, and an edit that makes its two faces\ncover the same part of the wall builds it): a rebuild chooses no other pairs, and checks the\nstored ones again (a pair that no longer faces across a wall within the thickness limits makes\nthe rebuild fail). The reply's `warning` lists what is not covered. A new body: with `stitch`\none, a solid where the sewn sheets close up and otherwise a surface body; without it a surface\nbody per sheet, or per piece of a sheet a joint cut in pieces. One undo step."
```

**0.53.0**

```json
"Make the mid-surfaces of a thin-walled solid: for each pair of faces that face each other\nacross material (flat walls; drafted walls, two planes tilted apart by up to 10 degrees, whose\nsurface is the plane bisecting them; and round walls), the surface halfway between them, joined where\nwalls meet, holes through both faces carried. Without `pairs`, the pairs the analysis is sure\nof are built (see `surface.midsurface_analyze`); pairs that need a decision are left out unless\n`include_review_pairs`. The feature stores the pairs chosen, including a chosen round pair that\nis not built yet (its `warning` names it on every rebuild, and an edit that makes its two faces\ncover the same part of the wall builds it): a rebuild chooses no other pairs, and checks the\nstored ones again (a pair that no longer faces across a wall within the thickness limits makes\nthe rebuild fail). The reply's `warning` lists what is not covered. A new body: with `stitch`\none, a solid where the sewn sheets close up and otherwise a surface body; without it a surface\nbody per sheet, or per piece of a sheet a joint cut in pieces. One undo step."
```

#### Value pair 2: ` /properties/max_thickness/description `

**0.52.0**

```json
"The thickest wall to pair across. Default: the analysis's suggestion (the thickest\nconfident wall thickness found, half as much again, below the next one)."
```

**0.53.0**

```json
"The thickest wall to pair across. A wall is taken when its thickness (a drafted wall's\nthickest section, two faces tilted apart) is no more than this plus the analysis's\ntolerance (about a millionth of the body's size), so a wall reported a hair over it can\nstill be taken. Default: the analysis's suggestion (the thickest confident\nwall thickness found, half as much again, below the next one)."
```

#### Value pair 3: ` /properties/min_aspect/description `

**0.52.0**

```json
"Walls whose span is less than this many times their thickness need a decision (chunky,\nnot shell-like). Default: 5. With `pairs`, it only decides which of the pairs not chosen\nthe `warning` says need a decision."
```

**0.53.0**

```json
"Walls whose span is less than this many times their thickness (a drafted wall's thickest)\nneed a decision (chunky, not shell-like). Default: 5. With `pairs`, it only decides which of the pairs not chosen\nthe `warning` says need a decision."
```

Native metadata comparison only; runtime compatibility is not verified.
