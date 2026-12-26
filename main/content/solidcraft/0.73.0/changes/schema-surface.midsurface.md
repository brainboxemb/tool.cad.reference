{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.midsurface — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-surface.midsurface.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.midsurface.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/tolerance ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Make the mid-surfaces of a thin-walled solid: for each pair of faces that face each other\nacross material (flat walls; drafted walls, two planes tilted apart by up to 10 degrees, whose\nsurface is the plane bisecting them; and round walls), the surface halfway between them, joined where\nwalls meet, holes through both faces carried. Without `pairs`, the pairs the analysis is sure\nof are built (see `surface.midsurface_analyze`); pairs that need a decision are left out unless\n`include_review_pairs`. The feature stores the pairs chosen, including a chosen round pair that\nis not built yet (its `warning` names it on every rebuild, and an edit that makes its two faces\ncover the same part of the wall builds it): a rebuild chooses no other pairs, and checks the\nstored ones again (a pair that no longer faces across a wall within the thickness limits makes\nthe rebuild fail). The reply's `warning` lists what is not covered. A new body: with `stitch`\none, a solid where the sewn sheets close up and otherwise a surface body; without it a surface\nbody per sheet, or per piece of a sheet a joint cut in pieces. One undo step."
```

**0.73.0**

```json
"Make the mid-surfaces of a thin-walled solid: for each pair of faces that face each other\nacross material (flat walls; drafted walls, two planes tilted apart by up to 10 degrees, whose\nsurface is the plane bisecting them; round walls; and freeform walls, two faces of any kind one\nthe other's offset, within `tolerance`), the surface halfway between them, joined where flat and\nround walls meet (a freeform wall's sheet keeps its own edges: see `joints`), holes through\nboth faces carried. Without `pairs`, the pairs the analysis is sure\nof are built (see `surface.midsurface_analyze`); pairs that need a decision are left out unless\n`include_review_pairs`. The feature stores the pairs chosen, including a chosen round pair that\nis not built yet (its `warning` names it on every rebuild, and an edit that makes its two faces\ncover the same part of the wall builds it): a rebuild chooses no other pairs, and checks the\nstored ones again (a pair that no longer faces across a wall within the thickness limits makes\nthe rebuild fail). The reply's `warning` lists what is not covered. A new body: with `stitch`\none, a solid where the sewn sheets close up and otherwise a surface body; without it a surface\nbody per sheet, or per piece of a sheet a joint cut in pieces. One undo step."
```

#### Value pair 2: ` /properties/tolerance `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/LengthExpr"
    },
    {
      "type": "null"
    }
  ],
  "description": "How far the sheet of a freeform wall may lie from the wall's true mid-surface (the centres\nof the balls that touch both faces). A freeform wall is two faces, at least one neither a\nplane nor a cylinder (a sphere, cone, torus or spline), one the other's offset: its sheet is\none face offset by half the wall, built when the other face is proved within twice this of\nthat offset (the wall is then `thickness` ± twice this thick everywhere, and the sheet within\nthis of the true mid-surface; the pair's `deviation` is the bound proved). A wall whose\nthickness varies by more is left for review with its thickness field. Default: each wall's\nown, 1% of its thickness and at most 0.05 mm. A shell element carries the wall's stiffness at\nits mid-surface: a sheet off it by 1% of the thickness changes the wall's bending stiffness by\nabout 0.1%, and the cap keeps a thick wall's sheet within what an exchanged model's own\ntolerance can tell. Flat, drafted and round walls' sheets are exact and do not read it."
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FeatureNotice/properties/contact/description ` | `` "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold)." `` | `` "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold)." `` |
| ` /$defs/PickedEdge ` | See value pair 2 | See value pair 2 |
| ` /properties/error ` | **Not present** | `` {"description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.", "type": ["string", "null"]} `` |
| ` /properties/ms/description ` | ` "How long the feature took to evaluate, in milliseconds." ` | `` "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since)." `` |
| ` /properties/picks ` | See value pair 5 | See value pair 5 |

#### Value pair 2: ` /$defs/PickedEdge `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Where one edge pick of a fillet or chamfer landed.",
  "properties": {
    "body": {
      "description": "The body the edge is on.",
      "type": "string"
    },
    "distance": {
      "description": "The distance from the pick to the edge, in mm; `null` where none is measured (a seam).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "edge": {
      "description": "The edge's name (as `model.faces` names its faces); empty when it has none.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "index": {
      "description": "The edge's index in its body's edge order (as `body_topology` lists them).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pick": {
      "description": "The point picked.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "pick",
    "body",
    "edge",
    "index",
    "distance"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /properties/picks `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A new fillet's or chamfer's edge picks, in the order given: the edge each one took and\nhow far the pick was from it. A pick farther off than a five-hundredth of its body's size\n(at least 0.001 mm) is also named in `warning`. Left out by every other feature.",
  "items": {
    "$ref": "#/$defs/PickedEdge"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
