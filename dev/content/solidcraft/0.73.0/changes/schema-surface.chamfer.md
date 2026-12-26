{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.chamfer — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-surface.chamfer.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.chamfer.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FilletFace/description ` | ` "One of the two faces to round between: a surface body (of one face) or a solid body, and a\npoint on the face. At most one of the two may be a solid." ` | ` "One of the two faces to round between: a surface body (of any number of faces) or a solid\nbody, and a point on the face. At most one of the two may be a solid." ` |
| ` /$defs/FilletFace/properties/body/description ` | See value pair 2 | See value pair 2 |
| ` /description ` | See value pair 3 | See value pair 3 |
| ` /properties/distance/description ` | See value pair 4 | See value pair 4 |
| ` /properties/flip/description ` | See value pair 5 | See value pair 5 |

#### Value pair 2: ` /$defs/FilletFace/properties/body/description `

**0.61.0**

```json
"The body, by name: a surface body of one face, or a solid body (the other of the two must\nthen be a surface body). A solid is never changed: the blend rolls on its picked face and\nis sewn to the surface, not joined to the solid."
```

**0.73.0**

```json
"The body, by name: a surface body (one face or several, such as a stitched or\nmulti-segment sheet), or a solid body (the other of the two must then be a surface body). A solid is never changed: the blend rolls on its picked face (and\non the faces joined to it that the seam runs on across) and is sewn to the surface, not joined to the solid."
```

#### Value pair 3: ` /description `

**0.61.0**

```json
"Bevel the seam between two surface bodies, or between a surface body and a face of a solid\nbody (`surface.chamfer`, #769): each is cut where the other meets it, keeping the side its\npoint is on; the kept pieces are sewn into `a`'s body (`b`'s is then gone, with `trim` both)\nand the seam is bevelled `distance` back along each surface, or `distance` along the\nreference surface and `distance2` along the other, or `distance` along the reference surface\nat `angle` to it. The reference surface is not `a` by default: it is whichever of the two\nfaces has its normal, at the middle of the seam on the sewn body, pointing most upward (+Z);\n`flip` takes the one pointing most downward (-Z) instead. Each surface body is one face. With\na solid (`a` or `b`, not both) the solid is left as it was, as for `surface.fillet`: only the\nsurface is cut back and sewn to the bevel (or the bevel alone, with `trim` none). The two must\nmeet along one seam (one edge once cut): more than one seam is refused. One undo step."
```

**0.73.0**

```json
"Bevel the seam between two surface bodies, or between a surface body and a face of a solid\nbody (`surface.chamfer`, #769): each is cut where the other meets it, keeping the side its\npoint is on; the kept pieces are sewn into `a`'s body (`b`'s is then gone, with `trim` both)\nand the seam is bevelled `distance` back along each surface, or `distance` along the\nreference surface and `distance2` along the other, or `distance` along the reference surface\nat `angle` to it. The reference surface is not `a` by default: it is whichever of the two\nfaces has its normal, at the middle of the seam on the sewn body, pointing most upward (along\nthe design's +Z when the chamfer is made: a part tilted afterwards keeps it as it is, and so\ndoes an edit that leaves both surfaces picked where they were);\n`flip` takes the one pointing most downward (-Z) instead. A surface may have several faces, as\nfor `surface.fillet`: the seam is bevelled across them, the bevels meeting in a mitre at a\nsharp edge of one surface. With a solid (`a` or `b`, not both) the solid is left as it was, as for `surface.fillet`: only the\nsurface is cut back and sewn to the bevel (or the bevel alone, with `trim` none). Where they\nmeet along more than one seam, every seam is bevelled, each with its own bevel and its\nreference surface chosen at that seam, so the reference may be `a` at one seam and `b` at\nanother; under the same `trim` (with `none`, one body per seam, as for `surface.fillet`); if\nany seam's bevel does not fit, nothing is made and the refusal names that seam by a point on\nit. A seam across several faces must keep one reference surface along its whole length: where\nthe rule would pick `a` at some of its edges and `b` at others, a bevel by `distance2` or\n`angle` is refused, naming the seam (`distance` alone builds it); seams that touch at a point\ncount as one seam here. Each surface must be kept in\none piece, as for `surface.fillet`. One undo step."
```

#### Value pair 4: ` /properties/distance/description `

**0.61.0**

```json
"A length (> 0). Alone: how far back along each of the two surfaces the bevel reaches.\nWith `distance2` or `angle`: how far back along the reference surface (the one facing most\nupward, +Z; most downward with `flip`)."
```

**0.73.0**

```json
"A length (> 0). Alone: how far back along each of the two surfaces the bevel reaches.\nWith `distance2` or `angle`: how far back along the reference surface (the one facing most\nupward, along the design's +Z when the chamfer is made; most downward with `flip`)."
```

#### Value pair 5: ` /properties/flip/description `

**0.61.0**

```json
"Default false: the reference surface (for `distance` with `distance2` or `angle`) is the\nface whose normal at the middle of the seam points most upward (+Z). True: the face\npointing most downward (-Z). Where both lean alike, either way takes the same face. No\neffect on an equal bevel (`distance` alone). It does not change what `a`, `b` or `trim`\nfirst mean."
```

**0.73.0**

```json
"Default false: the reference surface (for `distance` with `distance2` or `angle`) is the\nface whose normal at the middle of the seam points most upward, along the design's +Z when\nthe chamfer is made (a part tilted afterwards keeps it); where there are\nseveral seams, chosen at each seam on its own, so it may be `a` at one and `b` at\nanother; a seam across several faces whose edges would not all choose the same surface is\nrefused. Which way a surface's normal points is the way it was made or sewn. True: the face\npointing most downward (-Z). Where both lean alike in a tilted part, `a` is the reference, so\nthere the order of the two decides (with a solid the surface is, in either order; on a seam\nacross several faces, the one its other edges have); in a part that is not tilted, the seam's\nfirst face is. True always swaps the two. No\neffect on an equal bevel (`distance` alone). It does not change what `a`, `b` or `trim`\nfirst mean."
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
