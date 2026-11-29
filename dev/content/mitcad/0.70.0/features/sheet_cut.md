{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "sheet_cut",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/sheet_cut.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/sheet_cut.json)

Sheet Unfold, Refold and Flat Pattern \> Cut across bends

## Native reference text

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
