{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.midsurface_analyze — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-surface.midsurface_analyze.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.midsurface_analyze.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/tolerance ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Propose the mid-surface pairs of a thin-walled solid, without changing the design: each pair\nof faces that face each other across material, with its thickness, area, aspect, confidence\nand notes; every other face with the reason it is in no pair (a rim of a wall is accounted\nfor); the wall thicknesses found, with a limit suggested for each; and what building the\nconfident pairs would leave out."
```

**0.73.0**

```json
"Propose the mid-surface pairs of a thin-walled solid, without changing the design: each pair\nof faces that face each other across material, with its thickness, area, aspect, confidence\nand notes; every other face with the reason it is in no pair (a rim of a wall is accounted\nfor); the wall thicknesses found, with a limit suggested for each; where walls meet and how\ntheir sheets are joined there (the T, X and L joint lines between flat walls with their ends,\nthe circles where flat walls meet round ones) or why not; and what building the confident\npairs would leave out."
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
  "description": "How far a freeform wall's sheet may lie from its true mid-surface, as `surface.midsurface`\ntakes it: a wall proved within it is `high`, one whose thickness varies by more is left for\nreview (`varying`). Default: each wall's own, 1% of its thickness and at most 0.05 mm."
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/MidsurfaceJoint/description ` | ` "Where a flat wall meets a round wall, or two round walls meet, and how the analysis proposes\ntheir sheets meet." ` | ` "Where walls meet, and how their sheets meet: a flat wall and a round wall, two round walls, or\nflat walls (on a straight joint line)." ` |
| ` /$defs/MidsurfaceJoint/properties/ends ` | See value pair 2 | See value pair 2 |
| ` /$defs/MidsurfaceJoint/properties/kind/description ` | See value pair 3 | See value pair 3 |
| ` /$defs/MidsurfaceJoint/properties/pairs/description ` | See value pair 4 | See value pair 4 |
| ` /$defs/MidsurfaceJoint/properties/pairs/maxItems ` | ` 2 ` | **Not present** |
| ` /$defs/MidsurfaceJoint/properties/pairs/minItems ` | ` 2 ` | **Not present** |
| ` /$defs/MidsurfaceJoint/properties/warning ` | See value pair 7 | See value pair 7 |
| ` /$defs/MidsurfaceJoint/properties/why/description ` | See value pair 8 | See value pair 8 |
| ` /$defs/MidsurfaceLeftover/properties/reason/description ` | See value pair 9 | See value pair 9 |
| ` /$defs/MidsurfacePair/properties/deviation ` | See value pair 10 | See value pair 10 |
| ` /$defs/MidsurfacePair/properties/exact ` | See value pair 11 | See value pair 11 |
| ` /$defs/MidsurfacePair/properties/thickness_field ` | See value pair 12 | See value pair 12 |
| ` /$defs/MidsurfacePair/properties/tolerance ` | **Not present** | `` {"description": "For a freeform wall: the tolerance it was proved against, mm (`tolerance`, or its default).", "format": "double", "type": ["number", "null"]} `` |
| ` /$defs/MidsurfacePair/properties/wall ` | See value pair 14 | See value pair 14 |
| ` /$defs/MidsurfacePair/required ` | ` ["faces", "points", "thickness", "thinnest", "thickest", "draft", "thickness_origin", "thickness_gradient", "area", "coverage", "aspect", "confidence", "round", "filled_over", "notes"] ` | ` ["faces", "points", "thickness", "thinnest", "thickest", "draft", "thickness_origin", "thickness_gradient", "area", "coverage", "aspect", "confidence", "round", "wall", "filled_over", "notes"] ` |
| ` /properties/joints/description ` | See value pair 16 | See value pair 16 |

#### Value pair 2: ` /$defs/MidsurfaceJoint/properties/ends `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "For `l`, `t`, `x` and `star`: the joint line's two ends, mm, `[[x, y, z], [x, y, z]]`, on\nthe halfway planes of all the walls on it: where the stretch on which the same walls meet\nthe same way, with a sheet's edge the build puts on the line all along it, starts and ends\n(a rib's foot on a floor: from one end of the rib to the other, on the floor's halfway\nplane; a line where two walls cross for part of its length and one ends on the other for\nthe rest is an `x` and one or two `t`s).",
  "items": {
    "items": {
      "format": "double",
      "type": "number"
    },
    "maxItems": 3,
    "minItems": 3,
    "type": "array"
  },
  "maxItems": 2,
  "minItems": 2,
  "type": [
    "array",
    "null"
  ]
}
```

#### Value pair 3: ` /$defs/MidsurfaceJoint/properties/kind/description `

**0.61.0**

```json
"`circle` (proposed: the flat wall is square to the round wall's axis, and a build of both\npairs joins the sheets on the circle where the flat wall's halfway plane meets the round\nwall's halfway cylinder), `tangent` (the faces meet smoothly, as a bend and its leg: the\nsheets meet on the tangent line, no joint to make) or `not_joined` (see `why`). This is the\nanalysis, made before any pairs are chosen: whether a build made the joint is in that\nbuild's warning (a build that leaves either pair out, finds that the flat wall does not\nreach all the way round the round wall, or cannot carry the round sheet's end to the plane,\nsays the joint was not made)."
```

**0.73.0**

```json
"A flat wall and a round wall, or two round walls: `circle` (proposed: the flat wall is\nsquare to the round wall's axis, and a build of both pairs joins the sheets on the circle\nwhere the flat wall's halfway plane meets the round wall's halfway cylinder), `tangent`\n(the faces meet smoothly, as a bend and its leg: the sheets meet on the tangent line, no\njoint to make) or `not_joined` (see `why`). This is the analysis, made before any pairs are\nchosen: whether a build made the joint is in that build's warning (a build that leaves\neither pair out, finds that the flat wall does not reach all the way round the round wall,\nor cannot carry the round sheet's end to the plane, says the joint was not made).\n\nA freeform wall and any other wall: `tangent`, or `not_joined` (its sheet is not joined to\nanother yet).\n\nFlat walls, as a build of every pair listed in `pairs` (`include_review_pairs`) joins\nthem, read from that build's own joining: the sheets meet on the straight line their\nhalfway planes meet in, from one of `ends` to the other. `l`: two walls each ending on the\nline, a corner (two walls of a tray). `t`: one wall ending on the line and one running on\npast it on both sides (a rib standing on a floor). `x`: two walls each running on past the\nline on both sides (two ribs crossing). `star`: three walls or more on one line.\nA joint the build makes is listed made whatever the angle between the walls. `not_joined`\n(see `why`): the build leaves the first pair's sheet its own edge there and says so in its\nwarning, or the build moved both sheets onto the line but they share no stretch of it (the\nlower index first; the build says nothing about it), or two walls meet at a slight kink\n(their halfway planes within the angular tolerance of one plane, so no joint line is made;\n`why` gives the angle). Walls meeting at a slant are joined like square ones, and when such\na joint is not made `why` gives the build's reason. When the build would\nfail on one of these joints, every flat joint is `not_joined`, each two pairs once, and the\nfirst one's `why` holds the build's error. `unread` (see `why`): how the build joins the two\nflat walls is not known, so nothing is said either way (the build may join them): a sheet\nof either has curved edges in its outline, which joint lines are not read from yet (the\nbuild does not extend or trim such a sheet), or the joint lines could not be read at all\n(more than 10,000 meetings), when every two flat walls meeting are `unread`. A build of\nfewer pairs makes only the joints between the pairs it builds, and their ends may then lie\nelsewhere."
```

#### Value pair 4: ` /$defs/MidsurfaceJoint/properties/pairs/description `

**0.61.0**

```json
"The flat wall's pair and the round wall's, as indices into `pairs`; for two round walls,\ntheir two pairs, the lower index first."
```

**0.73.0**

```json
"The walls' pairs, as indices into `pairs`. A flat wall and a round wall: the flat wall's\npair, then the round wall's. Two round walls, or a freeform wall and another: their two\npairs, the lower index first. Flat\nwalls joined (`l`, `t`, `x`, `star`): every pair with a sheet on the joint line, in\nincreasing order (a wall the others cut in pieces is several pairs: a floor split by two\ncrossing ribs is four, each rib two). Flat walls `not_joined`: two pairs; when the build's\nwarning names the joint (it does on one pair's sheet), that pair first, then the one it\nmeets; when the build would fail, the lower index first. Flat walls `unread`: two pairs, the\nlower index first. Round entries always have two pairs; flat ones made have two or more."
```

#### Value pair 7: ` /$defs/MidsurfaceJoint/properties/warning `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "For `l`, `t`, `x` and `star`: what the build's warning still says about this joint, when it\nsays anything (a floor the line runs across has no edge of its own there, so the build\nnames the joint not made on the floor's sheet, though the rib's sheet ends on it): \"on the\nsheet of faces [a, b]: \" and then the build's note on that sheet word for word, several\njoined by \"; \". Every joint line that holds both pairs the note names carries it.",
  "type": [
    "string",
    "null"
  ]
}
```

#### Value pair 8: ` /$defs/MidsurfaceJoint/properties/why/description `

**0.61.0**

```json
"For `not_joined`: why, in words (a flat wall along the round wall's axis or across it at a\nslant, a round wall that does not go all the way round its axis, and two round walls\nmeeting, are not joined yet; a round wall that is not built)."
```

**0.73.0**

```json
"For `not_joined` and `unread`: why, in words (a flat wall along the round wall's axis or across it at a\nslant, a round wall that does not go all the way round its axis, and two round walls\nmeeting, are not joined yet; a round wall that is not built; two flat walls meeting at a\nslant, with the angle between their halfway planes in degrees, or whose sheets the build\nleaves apart; a freeform wall meeting another wall, whose sheet keeps its own edges; the\nbuild's error, when it would fail; for `unread`, the sheet with curved edges, or why the\njoint lines could not be read)."
```

#### Value pair 9: ` /$defs/MidsurfaceLeftover/properties/reason/description `

**0.61.0**

```json
"`rim` (the thin end of a paired wall: accounted for), `not_plane_or_cylinder`,\n`out_of_range` (a face looks back, `gap` mm away, past `max_thickness`), `too_thin` (a face\nlooks back nearer than `min_thickness`), `no_overlap` (a face looks back within the limits\nbut the two do not overlap), `too_steep` (a planar face looks back across material within\nthe limits, but the two lean `draft` degrees apart, past the 10 degrees a drafted wall may\nhave), `unchecked` (a planar face tilted toward it looks back, but the candidate could not be\nchecked exactly: what the two share, or a ray between them meeting a face the kernel cannot\ntest; the pair is not proposed, and the completeness entry says which), or\n`no_facing_face` (also for two planar faces leaning 45 degrees or more apart: a chamfer or\na slope is not looked at as a wall)."
```

**0.73.0**

```json
"`rim` (the thin end of a paired wall, of any surface kind: accounted for),\n`not_plane_or_cylinder` (a face neither a plane nor a cylinder that no face looks back at\nacross material within reach),\n`out_of_range` (a face looks back, `gap` mm away, past `max_thickness`), `too_thin` (a face\nlooks back nearer than `min_thickness`), `no_overlap` (a face looks back within the limits\nbut the two do not overlap), `too_steep` (a planar face looks back across material within\nthe limits, but the two lean `draft` degrees apart, past the 10 degrees a drafted wall may\nhave), `unchecked` (a planar face tilted toward it looks back, but the candidate could not be\nchecked exactly: what the two share, or a ray between them meeting a face the kernel cannot\ntest; the pair is not proposed, and the completeness entry says which), or\n`no_facing_face` (also for two planar faces leaning 45 degrees or more apart: a chamfer or\na slope is not looked at as a wall)."
```

#### Value pair 10: ` /$defs/MidsurfacePair/properties/deviation `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "For a freeform wall one face of which is proved the other's offset: the bound on how far\nits sheet will lie from the true mid-surface, mm (half the proved bound on the wall's\nthickness, plus the fit asked of the sheet). Absent where nothing was proved (`varying`): it\nis not built. Building proves the sheet itself against the offset it stands for, reports\nhalf the wall's bound plus that proved distance, and refuses a sheet past the tolerance.",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
}
```

#### Value pair 11: ` /$defs/MidsurfacePair/properties/exact `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "For a freeform wall: whether one face is the other's offset exactly (concentric spheres,\ncoaxial cones of one angle, tori of one ring, or a sheet whose offset definition is the\nother face: a thickened or shelled spline sheet), rather than proved within `deviation` (a\nfitted or exchanged face).",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 12: ` /$defs/MidsurfacePair/properties/thickness_field `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "For a freeform wall: its thickness at points of its mid-surface, `[[x, y, z], t]` (mm),\nthe balls read, at most 256 spread over both faces: what an FE shell model reads its\nthicknesses from where the wall varies.",
  "items": {
    "maxItems": 2,
    "minItems": 2,
    "prefixItems": [
      {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      {
        "format": "double",
        "type": "number"
      }
    ],
    "type": "array"
  },
  "type": "array"
}
```

#### Value pair 14: ` /$defs/MidsurfacePair/properties/wall `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "`flat`, `drafted`, `round`, or `freeform`: two faces of any kind (at least one neither a\nplane nor a cylinder), read through the balls that touch both. A freeform wall's\n`thickness` is its proved thickness where one face is proved the other's offset, else the\nmean of the balls read; `thinnest` and `thickest` are the least and greatest ball read (at a\ngrid of points of both faces: a sample, not a bound); `draft` the largest angle its faces'\nnormals lean from straight apart; `thickness_origin` a point of its mid-surface; `area` the\nmean of its faces' areas, times `coverage`, the share of the points read that met the other\nface. That mean is an estimate for the aspect, read before the sheet is made: it differs\nfrom the sheet's own area by `t² / 4` times the wall's total Gaussian curvature (Steiner's\nformula; 0 on a developable wall, 4π on a whole sphere, so 1448π against the sheet's 1444π\nmm² for radii 20 and 18).",
  "type": "string"
}
```

#### Value pair 16: ` /properties/joints/description `

**0.61.0**

```json
"Where a flat wall meets a round one, or two round walls meet, each two walls once: a\nproposed circle joint, meeting tangentially, or not joined and why (the build's warning\nsays which joints a build made)."
```

**0.73.0**

```json
"Where walls meet, and how their sheets meet. First a flat wall meeting a round one, or two\nround walls meeting, each two walls once: a proposed circle joint, meeting tangentially, or\nnot joined and why (the build's warning says which joints a build made). Then the flat\nwalls, as a build of every pair joins them: each joint line (`l`, `t`, `x`, `star`, with\nits ends), each two flat walls the build does not join, with why, and each two whose\njoint could not be read (`unread`), with why."
```

Native metadata comparison only; runtime compatibility is not verified.
