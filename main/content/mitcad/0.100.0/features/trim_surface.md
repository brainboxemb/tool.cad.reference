{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "trim_surface",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/trim_surface.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/trim_surface.json)

Feature definitions \> trim\_surface

## Native reference text

### trim_surface

```json
{"type": "trim_surface", "body": "F3.b0", "tool": "F4", "offset": 2, "extend": true,
 "keep": [[50, -1, 4]]}
{"type": "trim_surface", "body": "F3.b0", "tool": {"sketch": "F5", "curves": ["c1", "c4"]},
 "direction": [0, 0, 1], "keep": [[10, 5, 0]]}
{"type": "trim_surface", "body": "F3.b0", "tool": "F4", "keep_all": true}
```

A surface body cut by `tool` and only the pieces kept that the `keep`
points (mm, the component's coordinates; at least one) pick, the piece
nearest each. With `keep_all` (no `keep` then) every piece
stays, two or more, each a sheet of its own in the same body: the pieces
share no edge, so `keep_pieces` tells them apart. Faces joined at an edge
inside a tool body stay joined, and the tool must cut at least one sheet of
the body apart: sheets that were apart before do not count. The tool is `split_face`'s
([Face features](face-features.md#face-features-in-common)):
a plane (moved `offset` along its normal), a face of any body (continued
along its surface with `extend`, the default), a body, or sketch curves,
open or closed, swept both ways along `direction` (the sketch's normal when
left out; with `extend`, open chains that do not reach across the body are
lengthened first, as `split_body`'s: [Extend Splitting Tool lengthens open
sketch curves](solid-features.md#extend-splitting-tool-lengthens-open-sketch-curves),
`TrimSurfaceDef::curve_chains`). Pieces are the faces cut apart and joined
again where their edges meet away from the tool. The body keeps its id and
its faces their names (`#k` for the pieces of one face). A preview shows the
extended tool ([The extended tool of a split or
trim](solid-features.md#the-extended-tool-of-a-split-or-trim)).

```json
{"type": "trim_surface", "body": "F5.b0", "tool": {"feature": "F6"}, "keep": [[45, 40, 5]]}
```

The tool may also be a [curve feature](sketch-3d.md#curve-features)'s
curve lying on the surface, `{"feature": "F6"}` (`features/cut_tool.rs`,
`CutTool`): the surface is cut where the curve lies, with no sweep (the
kernel's `TrimTool::OnSurface`, `geometry/src/surface_edits.cpp`: each edge
of the curve imprinted on the faces by the general fuse). The curve's
pieces are its runs that join end to end (`cut_tool::curve_chains`).

- With `extend`, an open curve is lengthened at each free end that lies
  inside a face: along its tangent there in the face's parameters, to the
  boundary of the face it ends on (a face's whole period, a cylinder's
  side, counts half a turn each way). An end on a face's edge stays.
- The curve must lie on the body within 0.01 mm (the import's geometric
  tolerance): its edges are measured at 25 places each and
  given that distance as their tolerance. Farther, the feature fails with
  `the curve does not lie on the surface: pick a curve drawn on it` (the
  place farthest off painted, the distance in the detail); a curve that
  does not part the surface with `the curve does not cut the surface
  apart: it must run across it from boundary to boundary or close on
  itself`.
- `offset` (`only a plane can be offset, not a curve feature's curve`) and
  `direction` (`a direction applies to sketch curves, not a curve
  feature's curve`) are refused with a curve, and a feature that makes no
  curve as a surface extrusion's `curves` refuses it. The curve feature is
  a reference of the trim, read on every recompute: suppressed or failed,
  it has no curve and the trim says so. No extended tool preview is drawn
  for a curve.

Refused: a solid (`body … is a solid; Trim trims surface bodies (Split Body
divides solids)`), the body as its own tool (`body … cannot trim itself`),
no keep point (`no point picks the pieces to keep`), keep points beside
`keep_all` (`keep_all keeps every piece: leave out the keep points`), a
keep point that is not finite; the kernel fails a tool that does not cut the surface apart. A
face of the body or of a tool body that lies on a cylinder, cone, sphere,
torus or revolved surface across the surface's seam line without going
round its axis (a cap cut out of a cone over its seam line) is cut the same
wherever its edges start: a cut that fails or comes out invalid is made
again with such faces on their surface turned so that the seam line lies
opposite them, the same points, before it is refused (test:
`cli.trim_cone_cap_beside_seam_reported`).
Tests of the curve tool: `curve_feature_cut_5358_tests.rs`
(`core/model-tests/features-surface`, mock kernel),
`core/model/src/features/cut_tool.rs`, `geometry.surface_modelling`
(`test_curves_on_faces_split_them`)
and the Linux UI test `tools/ui-curve-feature-tools-test.sh`. Tests of
`keep_all`: `geometry.surface_modelling`
(`test_a_trim_keeps_every_piece_as_a_sheet`), `cli.trim_keep_all_pieces`
and `tools/ui-trim-keep-all-test.sh`.
Inputs, code and tests: [Surface modelling](#surface-modelling).
