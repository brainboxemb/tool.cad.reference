{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "surface.chamfer — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-surface.chamfer.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.chamfer.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/ChamferReferenceParam ` | **Not present** | ` {"description": "Which surface a two-sided Surface Chamfer's first distance is along, as the handler spells it\n(any case).", "enum": ["upward", "first", "second"], "type": "string"} ` |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/a/description ` | `` "One of the two faces (not necessarily the reference surface: see `flip`). Its body keeps\nthe result with `trim` both or first." `` | `` "One of the two faces (not necessarily the reference surface: see `reference`). Its body keeps\nthe result with `trim` both or first." `` |
| ` /properties/distance/description ` | See value pair 4 | See value pair 4 |
| ` /properties/flip/description ` | See value pair 5 | See value pair 5 |
| ` /properties/reference ` | See value pair 6 | See value pair 6 |

#### Value pair 2: ` /description `

**0.73.0**

```json
"Bevel the seam between two surface bodies, or between a surface body and a face of a solid\nbody (`surface.chamfer`, #769): each is cut where the other meets it, keeping the side its\npoint is on; the kept pieces are sewn into `a`'s body (`b`'s is then gone, with `trim` both)\nand the seam is bevelled `distance` back along each surface, or `distance` along the\nreference surface and `distance2` along the other, or `distance` along the reference surface\nat `angle` to it. The reference surface is not `a` by default: it is whichever of the two\nfaces has its normal, at the middle of the seam on the sewn body, pointing most upward (along\nthe design's +Z when the chamfer is made: a part tilted afterwards keeps it as it is, and so\ndoes an edit that leaves both surfaces picked where they were);\n`flip` takes the one pointing most downward (-Z) instead. A surface may have several faces, as\nfor `surface.fillet`: the seam is bevelled across them, the bevels meeting in a mitre at a\nsharp edge of one surface. With a solid (`a` or `b`, not both) the solid is left as it was, as for `surface.fillet`: only the\nsurface is cut back and sewn to the bevel (or the bevel alone, with `trim` none). Where they\nmeet along more than one seam, every seam is bevelled, each with its own bevel and its\nreference surface chosen at that seam, so the reference may be `a` at one seam and `b` at\nanother; under the same `trim` (with `none`, one body per seam, as for `surface.fillet`); if\nany seam's bevel does not fit, nothing is made and the refusal names that seam by a point on\nit. A seam across several faces must keep one reference surface along its whole length: where\nthe rule would pick `a` at some of its edges and `b` at others, a bevel by `distance2` or\n`angle` is refused, naming the seam (`distance` alone builds it); seams that touch at a point\ncount as one seam here. Each surface must be kept in\none piece, as for `surface.fillet`. One undo step."
```

**0.74.0**

```json
"Bevel the seam between two surface bodies, or between a surface body and a face of a solid\nbody (`surface.chamfer`, #769): each is cut where the other meets it, keeping the side its\npoint is on; the kept pieces are sewn into `a`'s body (`b`'s is then gone, with `trim` both)\nand the seam is bevelled `distance` back along each surface, or `distance` along the\nreference surface and `distance2` along the other, or `distance` along the reference surface\nat `angle` to it. `reference` names the reference surface: `a` (first) or `b` (second), at\nevery seam. It is not `a` by default (upward): it is whichever of the two\nfaces has its normal, at the middle of the seam on the sewn body, pointing most upward (along\nthe design's +Z when the chamfer is made: a part tilted afterwards keeps it as it is, and so\ndoes an edit that leaves both surfaces picked where they were);\n`flip` takes the one pointing most downward (-Z) instead (with `reference` first or second, the\nother surface). A surface may have several faces, as\nfor `surface.fillet`: the seam is bevelled across them, the bevels meeting in a mitre at a\nsharp edge of one surface. With a solid (`a` or `b`, not both) the solid is left as it was, as for `surface.fillet`: only the\nsurface is cut back and sewn to the bevel (or the bevel alone, with `trim` none). Where they\nmeet along more than one seam, every seam is bevelled, each with its own bevel and, by default,\nits reference surface chosen at that seam, so the reference may be `a` at one seam and `b` at\nanother; under the same `trim` (with `none`, one body per seam, as for `surface.fillet`); if\nany seam's bevel does not fit, nothing is made and the refusal names that seam by a point on\nit. A seam across several faces must keep one reference surface along its whole length: where\nthe default rule would pick `a` at some of its edges and `b` at others, a bevel by `distance2` or\n`angle` is refused, naming the seam (`distance` alone, or `reference` first or second, builds\nit); seams that touch at a point count as one seam here. Each surface must be kept in\none piece, as for `surface.fillet`. One undo step."
```

#### Value pair 4: ` /properties/distance/description `

**0.73.0**

```json
"A length (> 0). Alone: how far back along each of the two surfaces the bevel reaches.\nWith `distance2` or `angle`: how far back along the reference surface (the one facing most\nupward, along the design's +Z when the chamfer is made; most downward with `flip`)."
```

**0.74.0**

```json
"A length (> 0). Alone: how far back along each of the two surfaces the bevel reaches.\nWith `distance2` or `angle`: how far back along the reference surface (by default the one\nfacing most upward, along the design's +Z when the chamfer is made; most downward with\n`flip`; see `reference`)."
```

#### Value pair 5: ` /properties/flip/description `

**0.73.0**

```json
"Default false: the reference surface (for `distance` with `distance2` or `angle`) is the\nface whose normal at the middle of the seam points most upward, along the design's +Z when\nthe chamfer is made (a part tilted afterwards keeps it); where there are\nseveral seams, chosen at each seam on its own, so it may be `a` at one and `b` at\nanother; a seam across several faces whose edges would not all choose the same surface is\nrefused. Which way a surface's normal points is the way it was made or sewn. True: the face\npointing most downward (-Z). Where both lean alike in a tilted part, `a` is the reference, so\nthere the order of the two decides (with a solid the surface is, in either order; on a seam\nacross several faces, the one its other edges have); in a part that is not tilted, the seam's\nfirst face is. True always swaps the two. No\neffect on an equal bevel (`distance` alone). It does not change what `a`, `b` or `trim`\nfirst mean."
```

**0.74.0**

```json
"Default false: with `reference` upward, the reference surface (for `distance` with\n`distance2` or `angle`) is the face whose normal at the middle of the seam points most upward, along the design's +Z when\nthe chamfer is made (a part tilted afterwards keeps it); where there are\nseveral seams, chosen at each seam on its own, so it may be `a` at one and `b` at\nanother; a seam across several faces whose edges would not all choose the same surface is\nrefused. Which way a surface's normal points is the way it was made or sewn. True: the face\npointing most downward (-Z). Where both lean alike in a tilted part, `a` is the reference, so\nthere the order of the two decides (with a solid the surface is, in either order; on a seam\nacross several faces, the one its other edges have); in a part that is not tilted, the seam's\nfirst face is. True always swaps the two, also with `reference` first or second. No\neffect on an equal bevel (`distance` alone). It does not change what `a`, `b` or `trim`\nfirst mean."
```

#### Value pair 6: ` /properties/reference `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/ChamferReferenceParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "Which surface is the reference, for `distance` with `distance2` or `angle`. `upward` (the\ndefault): the one facing most upward, as `flip` describes. `first`: `a`; `second`: `b`; each\nat every seam and along all of it, whichever way the surfaces face, also where one of them is\na solid's face. No effect on an equal bevel (`distance` alone)."
}
```

Native metadata comparison only; runtime compatibility is not verified.
