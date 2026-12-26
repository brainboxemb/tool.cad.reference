{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.fillet — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-surface.fillet.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.fillet.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FilletFace/description ` | ` "One of the two faces to round between: a surface body (of one face) or a solid body, and a\npoint on the face. At most one of the two may be a solid." ` | ` "One of the two faces to round between: a surface body (of any number of faces) or a solid\nbody, and a point on the face. At most one of the two may be a solid." ` |
| ` /$defs/FilletFace/properties/body/description ` | See value pair 2 | See value pair 2 |
| ` /$defs/SurfaceFilletTypeParam ` | **Not present** | `` {"description": "Surface Fillet's cross-section, as the handler spells it (any case; `g2` is `curvature`).", "enum": ["constant", "chord", "curvature"], "type": "string"} `` |
| ` /description ` | See value pair 4 | See value pair 4 |
| ` /properties/trim/description ` | See value pair 5 | See value pair 5 |
| ` /properties/type ` | See value pair 6 | See value pair 6 |

#### Value pair 2: ` /$defs/FilletFace/properties/body/description `

**0.61.0**

```json
"The body, by name: a surface body of one face, or a solid body (the other of the two must\nthen be a surface body). A solid is never changed: the blend rolls on its picked face and\nis sewn to the surface, not joined to the solid."
```

**0.73.0**

```json
"The body, by name: a surface body (one face or several, such as a stitched or\nmulti-segment sheet), or a solid body (the other of the two must then be a surface body). A solid is never changed: the blend rolls on its picked face (and\non the faces joined to it that the seam runs on across) and is sewn to the surface, not joined to the solid."
```

#### Value pair 4: ` /description `

**0.61.0**

```json
"Round the seam between two surface bodies, or between a surface body and a face of a solid\nbody: each is cut where the other meets it, keeping the side its point is on; the kept pieces\nare sewn into `a`'s body (`b`'s is then gone) and the seam is rounded with a fillet of\n`radius`. Each surface body is one face. With a solid (`a` or `b`, not both) the solid is left\nas it was: the round is built where the ball touches the surface and the solid's picked face,\nand only the surface is cut back and sewn to it (or, with `trim` none, the round alone is a\nnew surface body); the result is not joined to the solid. The two must meet along one seam\n(one edge once cut): more than one seam is refused. One undo step."
```

**0.73.0**

```json
"Round the seam between two surface bodies, or between a surface body and a face of a solid\nbody: each is cut where the other meets it, keeping the side its point is on; the kept pieces\nare sewn into `a`'s body (`b`'s is then gone) and the seam is rounded with a fillet of\n`radius`. A surface may have several faces: the seam runs across them, one round face for each\nstretch of the seam between one face of each surface, and a surface's own edges (where two of\nits faces meet) are not rounded. Where the seam turns at a sharp edge of one surface, the two\nrounds run on and meet in a mitre that carries that edge on through them; at a smooth\n(tangent) edge they run on into each other smoothly. With a solid (`a` or `b`, not both) the solid is left\nas it was: the round is built where the ball touches the surface and the solid's picked face\n(where the seam runs on past that face's edges, every face of the solid it cuts through that\njoins the picked one, the rounds meeting in a mitre at a sharp edge), and only the surface is cut back and sewn to it (or, with `trim` none, the round alone is a\nnew surface body); the result is not joined to the solid. Where the kept pieces meet along\nmore than one seam (a flat sheet across an arched one meets it along two lines), every seam is\nrounded, each with its own round, under the same `trim`; if any seam's round does not fit,\nnothing is made and the refusal names that seam by a point on it. Each surface must be kept in\none piece: a surface cut into several pieces is refused with `trim` first or none, and with a\nsolid under any `trim`. A surface that ends inside the other without cutting it through (a\nwall standing on a larger floor) is refused by the trim. One undo step."
```

#### Value pair 5: ` /properties/trim/description `

**0.61.0**

```json
"What is left of the two surfaces. `both` (the default): each is cut back to the round and\nsewn to it, one body under `a`'s name (`b`'s body is gone). `first`: only `a` is cut back\nand sewn to the round; `b` is left as it was. `none`: neither changes, and the round alone\nis a new surface body. With a solid face, `both` and `first` alike cut back only the\nsurface and sew it to the round, under the surface's name (the solid is never cut)."
```

**0.73.0**

```json
"What is left of the two surfaces. `both` (the default): each is cut back to the round and\nsewn to it, one body under `a`'s name (`b`'s body is gone). `first`: only `a` is cut back\nand sewn to the round; `b` is left as it was. `none`: neither changes, and the round alone\nis a new surface body, all of a seam's rounds one body (across several faces they meet in\nmitres or run on into each other; where they meet along several seams, one body per seam, named in\nthe order of the rounds' face names (each round's first by name), which follow the\ndesign's history, not the order of the seams: tell the bodies apart by where they lie, not\nby their names' order; rounds that run into each other, as the halves of a closed seam,\nare one body).\nWith a solid face, `both` and `first` alike cut back only the surface and sew it to the\nround, under the surface's name (the solid is never cut). With several seams, `both` and\n`first` sew every round."
```

#### Value pair 6: ` /properties/type `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/SurfaceFilletTypeParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "The round's cross-section, as Fillet's `type` names it. `constant` (the default): a\ncircular arc of `radius`. `chord`: a circular arc whose chord, the width across the round\nbetween where it meets the two surfaces, is `radius`. `curvature` (also `g2`): a\ncurvature-continuous (G2) round, meeting the surfaces where a circular one of `radius`\nwould and matching their curvature there."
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
