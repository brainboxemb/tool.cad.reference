{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "sheet_unfold",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/sheet_unfold.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/sheet_unfold.json)

Sheet Unfold, Refold and Flat Pattern

## Native reference text

## Sheet Unfold, Refold and Flat Pattern

`sheet_unfold` and `sheet_refold` are timeline features of a valid native sheet
(mitcad#208). They change the actual evaluated body between folded and
developed configurations and keep every panel, bend and curve identity, so later
features, cuts and a Refold work on the same named material.

```json
{"type":"sheet_unfold","body":"F3.b0","stationary":{"feature":"F3","slot":0},
 "bends":[{"feature":"F4","slot":0}]}
```

`stationary` is a planar panel that stays fixed; `bends` is an explicit nonempty
set of distinct bends. Unselected bends keep their folded shape and move rigidly
with their panels. The labelled panel/bend graph is traversed from the fixed
panel across the registered tangent ports; coplanar panels whose boundaries
meet along a curve (a disc of a Face filling a round hole of another of its
regions, which no straight port pairs, mitcad#1942) are one material and move
together. A developed bend becomes the neutral
strip `[0, BA] x axial` in the tangent plane of the side it is reached from: the
front surface continues the neighbouring front surface, developed lengths are
neutral-surface lengths `|angle| * (r + K*t)`, and the panel beyond follows it
rigidly. A bend already open, a missing or stale bend record (its allowance no
longer matches the current rules), a stationary domain that is not a planar
panel, material not connected to the fixed panel through registered seams, or a
second graph path whose placement does not close (a non-developable cycle) fail
explicitly. Coplanar developed material of distinct panels and strips must not
overlap (shared seams are not overlaps); a self-overlap names both domains.
Folded configurations are checked for collisions by the constructed solid.

```json
{"type":"sheet_refold","body":"F3.b0","unfold":"F5",
 "bends":[{"feature":"F4","slot":0}]}
```

`unfold` is an earlier `sheet_unfold` of the same body. `bends` is the subset to
close and defaults to every bend still open by that Unfold. A bend opened by
another Unfold, or one already folded, is refused. Refold holds the panel that
the Unfold held, so it restores the folded placement exactly. It rebuilds the
cylinder from the bend's own radius, angle, K and material-side parity at the
current material; it never restores an old shape, so material edited while the
bend was open is folded with it. `sheet_state.opened` lists each open bend with
the Unfold that opened it (`by`) and its fixed panel (`stationary`). Nested and
partial Unfold/Refold operations are ordinary timeline features: suppression,
rollback, Undo and reopening give the configuration of the features before the
marker.

### Cut across bends

```json
{"type":"sheet_cut","body":"F3.b0","stationary":{"feature":"F3","slot":0},
 "open_bends":[{"feature":"F4","slot":0}],
 "profiles":[{"sketch":"F8","region":"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}]}
```

`sheet_cut` removes material through the thickness inside closed regions
(mitcad#208, production form mitcad#209). `profiles` may come from several
sketches; each sketch must lie on the front or back surface of the developed
`stationary` panel, and a region whose key no longer exists after a sketch edit
resolves as for extrusions, all pieces of a region the edit split, with a
warning ([Profile references after a sketch change](#profile-references-after-a-sketch-change)).
Regions may have holes, and several contours may overlap. The listed
`open_bends` are developed while `stationary` stays fixed (bends already open
stay open). Every chart developed into that plane is trimmed in one operation
whose seams are the registered ports, so a contour crossing a tangent line
splits both sides of the seam at the same axial position, and a strip can keep
several material pieces under one bend identity. A contour ending exactly on a
tangent line removes material on one side only: that interval stops being a
seam and becomes a free edge of the other side, also at the seam of a bend
that is not developed, when the panel's boundary keeps one stretch of it
(mitcad#280). The input configuration is
then restored: charts keep their coordinates, so the cut is folded with the
material and survives a later Unfold/Refold, rule edits and sketch edits that
change which seams it crosses. Fragments of one boundary curve get distinct
`piece` numbers ordered by their midpoints.

A domain the profiles cover completely is removed with its ports; a removed
bend also loses its record and its open state, so a later Unfold or Refold of
it fails ("not a bend of this sheet"). When the cut disconnects the material,
every connected piece becomes a body with its own sheet state (its charts,
ports, bends, open bends and lineage): the first piece in geometric order
(centre of mass, then the lower corner of the bounding box) keeps the body's
id, the others become the Cut's bodies `F<cut>.b0`, `F<cut>.b1`, ... in the
same component. A Flat Pattern item stays with the original body id. A cut
that reaches a seam to material that is not developed ("open that bend for
it"), a sketch off the fixed panel's surfaces, or profiles removing all
material fail; profiles that touch no material give a warning.

With `"mode": "straight"` (mitcad#242) the cut is an extrusion's: the profiles
of one sketch, anywhere, swept along the sketch's normal (`"flip": true`
against it) from the sketch's plane as far as `"extent"`
(`{"type": "distance", "distance": d}` or `{"type": "through_all"}`), are cut
from the folded sheet; it has no `stationary` or `open_bends`. Where the result
is still the sheet's material changed through its thickness, the domains are
re-derived from it as for an ordinary feature (below). Where the cut crosses a
bend or an inclined panel its walls follow the sweep, which the domains cannot
hold: the cut is kept in `sheet_state.overlays` (its profiles, frame,
direction, extent and the volume it removed) and is cut again from the solid
every later sheet feature rebuilds. A rebuild in which it would remove more
material than it did (material added later in its way) is refused, and so are
Unfold, Refold, Fold, Bend and the Flat Pattern of a sheet with overlays (its
developed form does not exist).

```json
{"type":"sheet_cut","body":"F3.b0","mode":"straight","extent":{"type":"through_all"},
 "flip":true,"profiles":[{"sketch":"F7","region":"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}]}
```

The developed chart of an opened bend keeps its chart coordinates: `u` along
the neutral strip from its stationary-side tangent line (`u = 0`) to the moving
side (`u = BA`), `v` along the axis. A bend's `folded_embedding` in
`sheet_state` is its cylinder while folded, and the cylinder refolding would
build while holding its `u = 0` side while it is open.

### Corner relief

```json
{"type":"sheet_corner_relief","body":"F3.b0",
 "bends":[{"feature":"F4","slot":0},{"feature":"F5","slot":0}],
 "relief":{"type":"round","width":6,"depth":2}}
```

`sheet_corner_relief` (mitcad#209) relieves the junction of two bends. The
junction is found with a panel held and the bends developed into its plane:
the panel both bends leave (`panel` selects it when they share several). Bends
that leave no common panel (mitcad#125: their panels meet through planar seams,
other panels or bends) are developed together with every bend on the seam path
between them, holding the panel next to the first bend on the shortest such
path, or `panel`, which must then join one of the two bends ("joins neither"
otherwise). `s` measures distance from the tangent line through which the
development reaches a bend (the one on the common panel) into its strip; the
`s = 0` lines meet at the junction `J0` and the centrelines (`s = BA/2`) at `C`,
which does not depend on that choice. The relief is cut from all material in
the panel's developed plane exactly as `sheet_cut` does, then the input
configuration returns. `relief` overrides the rules' `corner_relief`:

| `type` | Removed region |
|---|---|
| `round` | disc of diameter `width` centred at `C` |
| `rectangular` | the crossing of two bands of width `width` centred on the two centrelines: for perpendicular bends the square of side `width` centred at `C` with sides along both bends' developed directions, otherwise the parallelogram with sides parallel to both bend lines and `width` across each strip (area `width^2 / sin(angle)`; mitcad#125) |
| `tear` | exactly the crossing zone `0 <= s1 <= BA1`, `0 <= s2 <= BA2`, the minimum separation of the two bend zones; no size |

`depth` is used by bend reliefs only. Relief curves are generated curves of the
feature (`F<relief>/g<k>`) and keep that provenance through later cuts,
Unfold and Refold. Parallel bends (no junction), bends not connected through
registered seams, a relief that removes a whole panel or strip (the flange is
too short for it) or disconnects the sheet, and one reaching a seam of a
third, folded bend fail. A relief that removes nothing gives a warning.

### Flat Pattern

A Flat Pattern is a derived document item, one per sheet-metal body, saved in
the design file (`flat_patterns`). It is not a timeline feature and never a
body: body lists, occurrences and physical properties do not see it, and all
occurrences of a component share it. It is evaluated on demand at the timeline
marker from the body's current sheet state, so edits made after it was set are
included.

```json
{"cmd":"set_flat_pattern","body":"F3.b0","stationary":{"feature":"F3","slot":0},
 "x_axis":{"type":"panel_x"},"reference_side":"front"}
{"cmd":"remove_flat_pattern","body":"F3.b0"}
```

`set_flat_pattern` creates or changes the item; omitted fields keep their
previous values, and a new item fixes the body's first panel, the panel's own x
axis and the front side. It fails for a body that has no sheet state at the
marker or a panel the sheet does not have. Setting the same values again is no
undo step; each change and `remove_flat_pattern` is one undo step that
recomputes nothing.

Paste New and inserting a copy of a design (mitcad#125) copy the items of the
copied bodies, split pieces `F<cut>.b<k>` included, with their settings and the
fixed panel's feature mapped to its copy; each copy has its own item. A
component copied as bodies (made from bodies, or linked) has no sheet state
and no item.

```json
{"query":"flat_pattern","body":"F3.b0"}
```

Every bend is developed while the fixed panel stays where it is. The drawing
is in the fixed panel's material coordinates (its chart), so it does not move
with the body and does not depend on which bends the timeline has opened.
`reference_side: "back"` views the back surface: the drawing is mirrored
(`x -> -x`). A valid answer has `status: "valid"`, the source `sheet_version`,
`stationary`, `x_axis`, `reference_side`, `thickness`, the 3D `frame` of the
drawing on the viewed surface in the body's coordinates (`origin`, `x_axis`,
`y_axis`, `normal`), `regions` (the union of all developed charts: one closed
material region, exterior loop first, then holes, as exact bounded curves),
the developed `area`, the developed solid's `volume`, 2D `bounds`, `domains`
(`domain` and `to_flat`, each chart's isometry into the drawing) and `bends`.
Each bend has `bend`, signed `angle`, `radius`, `k_factor`, `allowance`,
`direction` (`up` when its inside is on the viewed side, otherwise `down`),
`centerlines` at `u = BA/2` and `tangents` at `u = 0` and `u = BA`, each line
clipped to the bend's remaining material. A sheet without a body or sheet state
at the marker gives `status: "unavailable"`; an invalid sheet, a stale or
inconsistent development, a self-overlap or a developed solid that does not
build gives `invalid`; a later failure that blocks the sheet gives `blocked`.
They return `diagnostics` and no `regions`, so nothing can be exported from
them. For an invalid or blocked sheet the one diagnostic says why in words,
as a sheet feature on that sheet does (mitcad#1636): the feature that took
the sheet meaning away by its name, its reason and a pointer to Sheet Cut
(`this body is no longer sheet metal: Extrude3 changed it in a way its sheet
metal cannot hold (it adds material where it crosses a bend); to cut across
bends, use Sheet Cut instead`), or the feature that failed on a blocked
sheet (`this body's sheet metal is blocked: Move1 failed on it`), without
internal ids; the browser's Flat Pattern row shows it. The sheet's stored
diagnostics with the features' ids are its `causes` (`feature`, `message`),
for agents. Every other diagnostic is in words too (mitcad#1639): the body
is "this body", the walls a failed development names are named by their
features as the timeline names them (`SheetFlange3`, `SheetFlange3 (wall
2)`, `SheetFlange1 (bend)`), the feature of an overlay by its name; the
same diagnostics with the ids (`body F3.b0 has no Flat Pattern`, `panel F6
slot 0 does not develop flat: …`) are its `details`, given only where they
differ. Omitting `body` lists every item. Repeated queries reuse the evaluation
while the sheet state, rules, settings and algorithm are unchanged.

```json
{"query":"flat_point","body":"F3.b0","flat":[2.8,10]}
{"query":"flat_point","body":"F3.b0","model":[3.5,10,-0.5]}
```

`flat_point` maps a drawing position to the body (`model`, on the front
surface), or a point of the body (inside its material) to the drawing (`flat`),
both with the `domain`, its `chart` coordinates and the material `depth` from
the front surface. A point outside the material fails. Both queries are
available through MCP's read-only query interface. The DXF export and what
the command UI asks follow (mitcad#210).
