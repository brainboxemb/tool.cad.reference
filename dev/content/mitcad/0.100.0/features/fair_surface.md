{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "fair_surface",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/fair_surface.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/fair_surface.json)

Feature definitions \> fair\_surface

## Native reference text

### fair_surface

```json
{"type": "fair_surface", "body": "F6.b0", "faces": ["F6:boundary"], "strength": 1, "iterations": 1,
 "keep_edges": true, "tolerance": 0.1}
```

The B-spline faces among `faces` (every face when left out) smoothed: each
step moves the inner control points `strength` (more than 0, at most 1;
default 1) of a damped bi-Laplacian step towards a net of less bending, for
`iterations` steps (1 to 1000; default 1), none farther than `tolerance` (a
parameter, mm, more than 0; no default) from where it was. The boundary row
of control points stays, so the faces keep meeting their neighbours; with
`keep_edges` (the default) the row next to it stays too, so they keep their
tangents there. Faces of other surface types are fair already and stay as
they are; a faired face must be bounded by its surface's parameter range
alone. The body keeps its id and the faces their names. A solid is
refused. Refused when added: `the fairing strength must be more than 0 and
at most 1, got …`, `the fairing takes 1 to 1000 iterations, got …`, `the
fairing tolerance must be greater than zero, got …`. The control points keep
their number; [rebuild_surface](#rebuild_surface) fits a face with fewer.

#### Imports and tests of the surface features

The `.solidcraft` import maps SolidCraft's surface blend, boundary patch,
network, match and fair to [blend_surface](#blend_surface),
[boundary_surface](#boundary_surface), [match_surface](#match_surface) and
[fair_surface](#fair_surface)
([core/import-solidcraft/docs/solidcraft.md](../../../import-solidcraft/docs/solidcraft.md)).

Tests of the surface modelling features (offset, ruled, extend, trim,
untrim, unstitch, reverse normal, blend, boundary, match, fair):
`core/model-tests/features-surface/src/surface_modelling_tests.rs` (mock
kernel), `geometry/tests/test_surface_modelling.cpp`
(`geometry.surface_modelling`, the input check on), the `.solidcraft` test
designs `surface-*` (`cli.import_solidcraft`, areas and boxes through the
OCCT kernel), `core/import-solidcraft/src/tests.rs`,
`tools/ui-surface-test.sh` and `tools/ui-surface-fill-test.sh` (the SURFACE
group on a hidden display).
