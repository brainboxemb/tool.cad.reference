{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "surface.midsurface_analyze — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-surface.midsurface_analyze.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.midsurface_analyze.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/MidsurfaceCompleteness/properties/bridged ` | **Not present** | ` {"description": "Concave root fillet faces whose built walls meet at a sharp joint (omitted when 0).", "format": "uint", "minimum": 0, "type": "integer"} ` |
| ` /$defs/MidsurfaceLeftover/properties/pairs/description ` | `` "For `rim`: the pairs (indices into `pairs`) whose walls hold it." `` | `` "For `rim` and `root_fillet`: the pairs (indices into `pairs`) whose walls hold or bridge it." `` |
| ` /$defs/MidsurfaceLeftover/properties/reason/description ` | See value pair 3 | See value pair 3 |
| ` /$defs/MidsurfacePair/properties/round/description ` | ` "Whether the wall is round (two coaxial cylinders)." ` | ` "Whether the wall is round (two coaxial cylinders, or two a little off coaxial)." ` |
| ` /$defs/MidsurfacePair/properties/thickest/description ` | See value pair 5 | See value pair 5 |
| ` /$defs/MidsurfacePair/properties/thickness_gradient/description ` | See value pair 6 | See value pair 6 |
| ` /$defs/MidsurfacePair/properties/thickness_origin/description ` | See value pair 7 | See value pair 7 |
| ` /$defs/MidsurfacePair/properties/thinnest/description ` | See value pair 8 | See value pair 8 |

#### Value pair 3: ` /$defs/MidsurfaceLeftover/properties/reason/description `

**0.77.0**

```json
"`rim` (the thin end of a paired wall, of any surface kind: accounted for),\n`not_plane_or_cylinder` (a face neither a plane nor a cylinder that no face looks back at\nacross material within reach),\n`out_of_range` (a face looks back, `gap` mm away, past `max_thickness`), `too_thin` (a face\nlooks back nearer than `min_thickness`), `no_overlap` (a face looks back within the limits\nbut the two do not overlap), `too_steep` (a planar face looks back across material within\nthe limits, but the two lean `draft` degrees apart, past the 10 degrees a drafted wall may\nhave), `unchecked` (a planar face tilted toward it looks back, but the candidate could not be\nchecked exactly: what the two share, or a ray between them meeting a face the kernel cannot\ntest; the pair is not proposed, and the completeness entry says which), or\n`no_facing_face` (also for two planar faces leaning 45 degrees or more apart: a chamfer or\na slope is not looked at as a wall)."
```

**0.79.0**

```json
"`rim` (the thin end of a paired wall, of any surface kind: accounted for),\n`root_fillet` (a concave cylindrical root fillet between flat or drafted walls whose sharp\nroot corner was reconstructed for joining: accounted for in `completeness.bridged` when both\nwalls are built and their sheets meet at the sharp joint),\n`not_plane_or_cylinder` (a face neither a plane nor a cylinder that no face looks back at\nacross material within reach),\n`out_of_range` (a face looks back, `gap` mm away, past `max_thickness`), `too_thin` (a face\nlooks back nearer than `min_thickness`), `no_overlap` (a face looks back within the limits\nbut the two do not overlap), `too_steep` (a planar face looks back across material within\nthe limits, but the two lean `draft` degrees apart, past the 10 degrees a drafted wall may\nhave), `unchecked` (a planar face tilted toward it looks back, but the candidate could not be\nchecked exactly: what the two share, or a ray between them meeting a face the kernel cannot\ntest; the pair is not proposed, and the completeness entry says which), or\n`no_facing_face` (also for two planar faces leaning 45 degrees or more apart: a chamfer or\na slope is not looked at as a wall)."
```

#### Value pair 5: ` /$defs/MidsurfacePair/properties/thickest/description `

**0.77.0**

```json
"The wall's thickest over the sheet (the area `thickness` is taken over), mm: `thickness`\nfor a flat or round wall. Read as `thinnest` is. `aspect` is read against it."
```

**0.79.0**

```json
"The wall's thickest over the sheet (the area `thickness` is taken over), mm: `thickness`\nfor a flat wall or a round one with one axis, and for one with its axes apart the bound on\nthe other side. Read as `thinnest` is. `aspect` is read against it."
```

#### Value pair 6: ` /$defs/MidsurfacePair/properties/thickness_gradient/description `

**0.77.0**

```json
"How the thickness changes across the sheet, mm per mm (a vector in world coordinates):\nthe wall at a point `p` of the sheet (on its plane, such as a mesh node of the\nmid-surface) is `thickness + thickness_gradient · (p - thickness_origin)` thick.\n`[0, 0, 0]` for a flat or round wall. For a drafted wall it lies in the sheet, square to\nthe line where the two faces' planes meet, pointing the way the wall gets thicker (away\nfrom that line), and is `2 tan(draft / 2)` long: it is linear across the sheet, so this\nis exact, and an FE shell model reads its element or node thicknesses from it (the mean\nalone is wrong for a taper). Both fields are the pair's own, over its sheet before the joints: where a joint\nmoves the sheet's edge into a neighbouring wall (a leg into its base plate), the field\nthere extrapolates this pair's two planes; it does not measure the neighbour."
```

**0.79.0**

```json
"How the thickness changes across the sheet, mm per mm (a vector in world coordinates):\nthe wall at a point `p` of the sheet (on its plane, such as a mesh node of the\nmid-surface) is `thickness + thickness_gradient · (p - thickness_origin)` thick.\n`[0, 0, 0]` for a flat or round wall. A round wall whose `thinnest` and `thickest` differ\n(its two faces' axes lie apart) is not that thick at every point: the formula then gives only\nthe one thickness its sheet is made for, and the two bound the wall. For a drafted wall it lies in the sheet, square to\nthe line where the two faces' planes meet, pointing the way the wall gets thicker (away\nfrom that line), and is `2 tan(draft / 2)` long: it is linear across the sheet, so this\nis exact, and an FE shell model reads its element or node thicknesses from it (the mean\nalone is wrong for a taper). Both fields are the pair's own, over its sheet before the joints: where a joint\nmoves the sheet's edge into a neighbouring wall (a leg into its base plate), the field\nthere extrapolates this pair's two planes; it does not measure the neighbour."
```

#### Value pair 7: ` /$defs/MidsurfacePair/properties/thickness_origin/description `

**0.77.0**

```json
"A point (mm, world coordinates) where the wall is `thickness` thick: for a drafted wall\nthe centroid of its sheet before the joints, where its mean holds; for a flat wall a point\nof its mid-plane, for a round one a point of its axis. With `thickness_gradient` it gives\nthe thickness anywhere on the sheet."
```

**0.79.0**

```json
"A point (mm, world coordinates) where the wall is `thickness` thick: for a drafted wall\nthe centroid of its sheet before the joints, where its mean holds; for a flat wall a point\nof its mid-plane, for a round one a point of its axis. With `thickness_gradient` it gives\nthe thickness anywhere on the sheet, except of a round wall whose two faces' axes lie apart\n(its `thinnest` and `thickest` differ)."
```

#### Value pair 8: ` /$defs/MidsurfacePair/properties/thinnest/description `

**0.77.0**

```json
"The wall's thinnest over the sheet (the area `thickness` is taken over), mm: `thickness`\nfor a flat or round wall. Where that area has a curved edge it is read through points on\nthe edge at a sag s of 1e-4 × the body's size (its bounding-box diagonal, mm), never under\n1e-4 mm: on an arc within s × 2 tan(draft / 2), under a micrometre for most parts. The\npoints are a sample, not a bound: on a spline edge with an S-bend the value can be off by\nmore. The thickness limits take a pair when its thinnest and thickest both lie within\nthem (and the analysis's tolerance)."
```

**0.79.0**

```json
"The wall's thinnest over the sheet (the area `thickness` is taken over), mm: `thickness`\nfor a flat wall or a round one with one axis; for a round wall whose two faces' axes lie a\nlittle apart, a bound (the radii's difference less how far apart they lie). Where that area\nhas a curved edge it is read through points on the edge at a sag s of 1e-4 × the body's size\n(its bounding-box diagonal, mm), never under 1e-4 mm: on an arc within s × 2 tan(draft / 2),\nunder a micrometre for most parts. The points are a sample, not a bound: on a spline edge\nwith an S-bend the value can be off by more. The thickness limits take a pair when its\nthinnest and thickest both lie within them (and the analysis's tolerance); a round wall whose\naxes lie apart, when its `thickness` does."
```

Native metadata comparison only; runtime compatibility is not verified.
