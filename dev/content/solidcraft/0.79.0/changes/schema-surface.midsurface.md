{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "surface.midsurface — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-surface.midsurface.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.midsurface.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/bridge_root_fillets ` | See value pair 1 | See value pair 1 |
| ` /properties/tolerance/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /properties/bridge_root_fillets `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "default": null,
  "description": "Carry walls joined by a root fillet to the sharp corner behind it, where their sheets meet\n(sheets that cannot be joined there end at the fillet, and the `warning` says so). False: each\nwall's sheet ends at its fillet. Default: true. A redefine that leaves it out keeps what the\nfeature has: a midsurface saved before this has false. Changing it there can move the steps made\nfrom its sheets to other sheets.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 2: ` /properties/tolerance/description `

**0.77.0**

```json
"How far the sheet of a freeform wall may lie from the wall's true mid-surface (the centres\nof the balls that touch both faces). A freeform wall is two faces, at least one neither a\nplane nor a cylinder (a sphere, cone, torus or spline), one the other's offset: its sheet is\none face offset by half the wall, built when the other face is proved within twice this of\nthat offset (the wall is then `thickness` ± twice this thick everywhere, and the sheet within\nthis of the true mid-surface; the pair's `deviation` is the bound proved). A wall whose\nthickness varies by more is left for review with its thickness field. Default: each wall's\nown, 1% of its thickness and at most 0.05 mm. A shell element carries the wall's stiffness at\nits mid-surface: a sheet off it by 1% of the thickness changes the wall's bending stiffness by\nabout 0.1%, and the cap keeps a thick wall's sheet within what an exchanged model's own\ntolerance can tell. Flat, drafted and round walls' sheets are exact and do not read it."
```

**0.79.0**

```json
"How far the sheet of a freeform wall may lie from the wall's true mid-surface (the centres\nof the balls that touch both faces). A freeform wall is two faces, at least one neither a\nplane nor a cylinder (a sphere, cone, torus or spline), one the other's offset: its sheet is\none face offset by half the wall, built when the other face is proved within twice this of\nthat offset (the wall is then `thickness` ± twice this thick everywhere, and the sheet within\nthis of the true mid-surface; the pair's `deviation` is the bound proved). A wall whose\nthickness varies by more is left for review with its thickness field. Default: each wall's\nown, 1% of its thickness and at most 0.05 mm. A shell element carries the wall's stiffness at\nits mid-surface: a sheet off it by 1% of the thickness changes the wall's bending stiffness by\nabout 0.1%, and the cap keeps a thick wall's sheet within what an exchanged model's own\ntolerance can tell. A round wall whose two faces' axes lie a little apart (a bend's rounds) is\nbuilt when they are no further apart than this. Flat and drafted walls' sheets, and those of\nround walls with one axis, are exact and do not read it."
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/BoundarySide ` | See value pair 1 | See value pair 1 |
| ` /$defs/BrokenFeature ` | See value pair 2 | See value pair 2 |
| ` /$defs/EdgeReport ` | See value pair 3 | See value pair 3 |
| ` /$defs/Metric ` | See value pair 4 | See value pair 4 |
| ` /$defs/Verdict ` | **Not present** | ` {"enum": ["smooth", "curvature_jump", "sharp", "gap"], "type": "string"} ` |
| ` /properties/broken ` | **Not present** | `` {"description": "A fillet or chamfer made with `after` and `allow_errors: true`: the later features it\nbroke; empty when it broke none. Left out otherwise.", "items": {"$ref": "#/$defs/BrokenFeature"}, "type": ["array", "null"]} `` |
| ` /properties/sides ` | See value pair 7 | See value pair 7 |

#### Value pair 1: ` /$defs/BoundarySide `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "How one side of a boundary surface meets the faces beside it, measured on the surface as built.",
  "properties": {
    "body": {
      "description": "The body its edges are on.",
      "type": "string"
    },
    "continuity": {
      "description": "The continuity asked for: g1 or g2.",
      "type": "string"
    },
    "curve": {
      "description": "The curve: `U1` is the first of `u`, `V2` the second of `v`.",
      "type": "string"
    },
    "edges": {
      "description": "Each of the curve's edges, as `inspect.continuity` reports a seam at its default stations\nand tolerances: the largest gap, angle and curvature difference, each with its place in the\nworld. Of an edge that runs on past the surface's corners, the part between them. `edge` is\nthe edge's index in `body`, or with `operation: join` in the joined body, where one edge can\nbe several seams.",
      "items": {
        "$ref": "#/$defs/EdgeReport"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "skipped": {
      "description": "Edges left out of the measurement.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "unmeasured": {
      "description": "Edges that could not be measured.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "curve",
    "body",
    "continuity",
    "edges",
    "skipped",
    "unmeasured"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/BrokenFeature `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "A feature a move broke, which worked before.",
  "properties": {
    "error": {
      "description": "Why it fails now.",
      "type": "string"
    },
    "feature": {
      "description": "The feature's name.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "feature",
    "error"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/EdgeReport `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "properties": {
    "curvature_change_jump_per_mm2": {
      "$ref": "#/$defs/Metric"
    },
    "curvature_change_rate_jump_per_mm3": {
      "$ref": "#/$defs/Metric"
    },
    "curvature_jump_per_mm": {
      "$ref": "#/$defs/Metric"
    },
    "edge": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "gap_mm": {
      "$ref": "#/$defs/Metric"
    },
    "length_mm": {
      "format": "double",
      "type": "number"
    },
    "normal_angle_deg": {
      "$ref": "#/$defs/Metric"
    },
    "order": {
      "description": "The highest continuity order met along the whole edge (`g0`…`g4`), null where the faces do\nnot meet.",
      "type": [
        "string",
        "null"
      ]
    },
    "samples": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "verdict": {
      "$ref": "#/$defs/Verdict"
    }
  },
  "required": [
    "edge",
    "length_mm",
    "samples",
    "gap_mm",
    "normal_angle_deg",
    "curvature_jump_per_mm",
    "curvature_change_jump_per_mm2",
    "curvature_change_rate_jump_per_mm3",
    "order",
    "verdict"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/Metric `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "properties": {
    "at": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "edge_fraction": {
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "value": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "value",
    "at",
    "edge_fraction"
  ],
  "type": "object"
}
```

#### Value pair 7: ` /properties/sides `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "A boundary surface's sides with g1 or g2, `u` before `v`: how the surface meets the faces\nbeside each. Left out by every other feature, and where no side has either.",
  "items": {
    "$ref": "#/$defs/BoundarySide"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
