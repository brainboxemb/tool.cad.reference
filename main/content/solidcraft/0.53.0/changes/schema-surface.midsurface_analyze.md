{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "surface.midsurface_analyze — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-surface.midsurface_analyze.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/surface.midsurface_analyze.md)

[Current command](../commands/surface.midsurface_analyze.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/max_thickness/description ` | See value pair 1 | See value pair 1 |
| ` /properties/min_aspect/description ` | ` "Walls whose span is less than this many times their thickness need a decision. Default: 5." ` | ` "Walls whose span is less than this many times their thickness (a drafted wall's thickest)\nneed a decision. Default: 5." ` |
| ` /properties/min_thickness/description ` | ` "The thinnest wall to pair across. Default: 0." ` | ` "The thinnest wall to pair across. A wall is taken when its thickness (a drafted wall's\nthinnest section) is no less than this less the analysis's tolerance. Default: 0." ` |

#### Value pair 1: ` /properties/max_thickness/description `

**0.52.0**

```json
"The thickest wall to pair across. Default: the suggestion from a first look at the body."
```

**0.53.0**

```json
"The thickest wall to pair across. A wall is taken when its thickness (a drafted wall's\nthickest section, two faces tilted apart) is no more than this plus the analysis's\ntolerance (about a millionth of the body's size), so a wall reported a hair over it can\nstill be taken. Default: the suggestion from a first look at the body."
```

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/MidsurfaceCluster/properties/suggested_limit/description ` | See value pair 1 | See value pair 1 |
| ` /$defs/MidsurfaceJoint ` | See value pair 2 | See value pair 2 |
| ` /$defs/MidsurfaceLeftover/properties/draft ` | **Not present** | `` {"description": "For `too_steep`: the angle between the two faces, degrees.", "format": "double", "type": ["number", "null"]} `` |
| ` /$defs/MidsurfaceLeftover/properties/gap/description ` | See value pair 4 | See value pair 4 |
| ` /$defs/MidsurfaceLeftover/properties/reason/description ` | See value pair 5 | See value pair 5 |
| ` /$defs/MidsurfacePair/properties/area/description ` | ` "The sheet's area before its joints are made, mm²." ` | ` "The sheet's area before its joints are made, mm² (a slanted bore's hole is its exact\nsection on the halfway plane, an ellipse)." ` |
| ` /$defs/MidsurfacePair/properties/aspect/description ` | `` "The square root of the area over the thickness: below `min_aspect`, not shell-like." `` | `` "The square root of the area over the thickness (`thickest`): below `min_aspect`, not\nshell-like." `` |
| ` /$defs/MidsurfacePair/properties/draft ` | See value pair 8 | See value pair 8 |
| ` /$defs/MidsurfacePair/properties/filled_over/description ` | See value pair 9 | See value pair 9 |
| ` /$defs/MidsurfacePair/properties/thickest ` | **Not present** | `` {"description": "The wall's thickest over the sheet (the area `thickness` is taken over), mm: `thickness`\nfor a flat or round wall. Read as `thinnest` is. `aspect` is read against it.", "format": "double", "type": "number"} `` |
| ` /$defs/MidsurfacePair/properties/thickness/description ` | See value pair 11 | See value pair 11 |
| ` /$defs/MidsurfacePair/properties/thickness_gradient ` | See value pair 12 | See value pair 12 |
| ` /$defs/MidsurfacePair/properties/thickness_origin ` | See value pair 13 | See value pair 13 |
| ` /$defs/MidsurfacePair/properties/thinnest ` | See value pair 14 | See value pair 14 |
| ` /$defs/MidsurfacePair/required ` | ` ["faces", "points", "thickness", "area", "coverage", "aspect", "confidence", "round", "filled_over", "notes"] ` | ` ["faces", "points", "thickness", "thinnest", "thickest", "draft", "thickness_origin", "thickness_gradient", "area", "coverage", "aspect", "confidence", "round", "filled_over", "notes"] ` |
| ` /properties/joints ` | See value pair 16 | See value pair 16 |
| ` /required ` | ` ["body", "max_thickness", "min_thickness", "pairs", "leftovers", "clusters", "completeness"] ` | ` ["body", "max_thickness", "min_thickness", "pairs", "leftovers", "clusters", "joints", "completeness"] ` |

#### Value pair 1: ` /$defs/MidsurfaceCluster/properties/suggested_limit/description `

**0.52.0**

```json
"A `max_thickness` that takes this wall thickness and thinner ones, and no thicker one."
```

**0.53.0**

```json
"A `max_thickness` that takes this wall thickness and thinner ones and, where a limit can\npart them, no thicker one: short of the next thicker pair (more than the analysis's\ntolerance past it); where the next lies within that tolerance, the cluster's own (half as\nmuch again), which takes the next as well."
```

#### Value pair 2: ` /$defs/MidsurfaceJoint `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "Where a flat wall meets a round wall, or two round walls meet, and how the analysis proposes\ntheir sheets meet.",
  "properties": {
    "centre": {
      "description": "For `circle`: the proposed joint circle's centre, on the round wall's axis in the flat\nwall's halfway plane.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kind": {
      "description": "`circle` (proposed: the flat wall is square to the round wall's axis, and a build of both\npairs joins the sheets on the circle where the flat wall's halfway plane meets the round\nwall's halfway cylinder), `tangent` (the faces meet smoothly, as a bend and its leg: the\nsheets meet on the tangent line, no joint to make) or `not_joined` (see `why`). This is the\nanalysis, made before any pairs are chosen: whether a build made the joint is in that\nbuild's warning (a build that leaves either pair out, finds that the flat wall does not\nreach all the way round the round wall, or cannot carry the round sheet's end to the plane,\nsays the joint was not made).",
      "type": "string"
    },
    "pairs": {
      "description": "The flat wall's pair and the round wall's, as indices into `pairs`; for two round walls,\ntheir two pairs, the lower index first.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "radius": {
      "description": "For `circle`: the proposed joint circle's radius, the round wall's halfway radius, mm.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "why": {
      "description": "For `not_joined`: why, in words (a flat wall along the round wall's axis or across it at a\nslant, a round wall that does not go all the way round its axis, and two round walls\nmeeting, are not joined yet; a round wall that is not built).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "pairs",
    "kind"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/MidsurfaceLeftover/properties/gap/description `

**0.52.0**

```json
"For `out_of_range`, `too_thin` and `no_overlap`: how far away the facing face is, mm."
```

**0.53.0**

```json
"For `out_of_range`, `too_thin` and `no_overlap`: how far away the facing face is, mm. When\nthe two are drafted (tilted apart), measured across the wall between them: for\n`out_of_range` its thickest (or, for a wall far past the limit, a thickness it is at\nleast; for drafted faces that share no area, the least distance across, an estimate of\nthe gap; for drafted faces too far apart with a face between them, the greatest distance\nacross, which may span more than one wall: neither is one wall's thickness), for\n`too_thin` its thinnest, for `no_overlap` the least it would be between the two faces.\nFor `too_steep`: the wall's thinnest, mm."
```

#### Value pair 5: ` /$defs/MidsurfaceLeftover/properties/reason/description `

**0.52.0**

```json
"`rim` (the thin end of a paired wall: accounted for), `not_plane_or_cylinder`,\n`out_of_range` (a face looks back, `gap` mm away, past `max_thickness`), `too_thin` (a face\nlooks back nearer than `min_thickness`), `no_overlap` (a face looks back within the limits\nbut the two do not overlap), or `no_facing_face`."
```

**0.53.0**

```json
"`rim` (the thin end of a paired wall: accounted for), `not_plane_or_cylinder`,\n`out_of_range` (a face looks back, `gap` mm away, past `max_thickness`), `too_thin` (a face\nlooks back nearer than `min_thickness`), `no_overlap` (a face looks back within the limits\nbut the two do not overlap), `too_steep` (a planar face looks back across material within\nthe limits, but the two lean `draft` degrees apart, past the 10 degrees a drafted wall may\nhave), `unchecked` (a planar face tilted toward it looks back, but the candidate could not be\nchecked exactly: what the two share, or a ray between them meeting a face the kernel cannot\ntest; the pair is not proposed, and the completeness entry says which), or\n`no_facing_face` (also for two planar faces leaning 45 degrees or more apart: a chamfer or\na slope is not looked at as a wall)."
```

#### Value pair 8: ` /$defs/MidsurfacePair/properties/draft `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "The angle between the two faces, degrees: 0 for a flat or round wall; more than 0.5 and at\nmost 10 for a drafted wall (two planes tilted apart, its sheet on the plane bisecting them).",
  "format": "double",
  "type": "number"
}
```

#### Value pair 9: ` /$defs/MidsurfacePair/properties/filled_over/description `

**0.52.0**

```json
"Openings that do not go straight through (in one face only, a boss's foot or a pocket; or\nclosed or narrowing between the faces, a counterbored bore) the sheet is filled over, mm²."
```

**0.53.0**

```json
"Openings that do not go straight through (in one face only, a boss's foot or a pocket; or\nclosed or narrowing between the faces, a counterbored bore) the sheet is filled over, mm²,\nbefore its joints are made: a round wall joined to it (see `joints`) takes back its foot."
```

#### Value pair 11: ` /$defs/MidsurfacePair/properties/thickness/description `

**0.52.0**

```json
"The wall's thickness, mm."
```

**0.53.0**

```json
"The wall's thickness, mm. For a drafted wall, its mean over the sheet (what the sheet\ncarries), measured along the sheet's normal: over what the two faces' outlines share less\nthe openings through both, an opening in one face only (filled over, see\n`filled_over`) counted as the wall the two planes bound there. `thinnest` and\n`thickest` give its range over the same area."
```

#### Value pair 12: ` /$defs/MidsurfacePair/properties/thickness_gradient `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "How the thickness changes across the sheet, mm per mm (a vector in world coordinates):\nthe wall at a point `p` of the sheet (on its plane, such as a mesh node of the\nmid-surface) is `thickness + thickness_gradient · (p - thickness_origin)` thick.\n`[0, 0, 0]` for a flat or round wall. For a drafted wall it lies in the sheet, square to\nthe line where the two faces' planes meet, pointing the way the wall gets thicker (away\nfrom that line), and is `2 tan(draft / 2)` long: it is linear across the sheet, so this\nis exact, and an FE shell model reads its element or node thicknesses from it (the mean\nalone is wrong for a taper). Both fields are the pair's own, over its sheet before the joints: where a joint\nmoves the sheet's edge into a neighbouring wall (a leg into its base plate), the field\nthere extrapolates this pair's two planes; it does not measure the neighbour.",
  "items": {
    "format": "double",
    "type": "number"
  },
  "maxItems": 3,
  "minItems": 3,
  "type": "array"
}
```

#### Value pair 13: ` /$defs/MidsurfacePair/properties/thickness_origin `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "A point (mm, world coordinates) where the wall is `thickness` thick: for a drafted wall\nthe centroid of its sheet before the joints, where its mean holds; for a flat wall a point\nof its mid-plane, for a round one a point of its axis. With `thickness_gradient` it gives\nthe thickness anywhere on the sheet.",
  "items": {
    "format": "double",
    "type": "number"
  },
  "maxItems": 3,
  "minItems": 3,
  "type": "array"
}
```

#### Value pair 14: ` /$defs/MidsurfacePair/properties/thinnest `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "The wall's thinnest over the sheet (the area `thickness` is taken over), mm: `thickness`\nfor a flat or round wall. Where that area has a curved edge it is read through points on\nthe edge at a sag s of 1e-4 × the body's size (its bounding-box diagonal, mm), never under\n1e-4 mm: on an arc within s × 2 tan(draft / 2), under a micrometre for most parts. The\npoints are a sample, not a bound: on a spline edge with an S-bend the value can be off by\nmore. The thickness limits take a pair when its thinnest and thickest both lie within\nthem (and the analysis's tolerance).",
  "format": "double",
  "type": "number"
}
```

#### Value pair 16: ` /properties/joints `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "Where a flat wall meets a round one, or two round walls meet, each two walls once: a\nproposed circle joint, meeting tangentially, or not joined and why (the build's warning\nsays which joints a build made).",
  "items": {
    "$ref": "#/$defs/MidsurfaceJoint"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
