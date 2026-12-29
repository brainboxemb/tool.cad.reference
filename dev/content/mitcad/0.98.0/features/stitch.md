{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "stitch",
  "type": "reference",
  "url": "/mitcad/0.98.0/features/stitch.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.98.0/features/stitch.json)

Feature definitions \> stitch

## Native reference text

### stitch

```json
{"type": "stitch", "bodies": ["F2.b0", "F4.b0", "F6.b0"], "tolerance": 0.01}
```

The bodies' faces sewn together where their edges meet within `tolerance`
(mm; 0 for the kernel's own precision, 1e-6 mm). Inputs and code: as
[patch](#patch)'s (`features/stitch.rs`).

- The first body keeps its uid and becomes the sewn body: a solid where
  the faces close up (a closed shell), else a surface body; the others are
  consumed. The faces keep their names. Faces that meet nothing stay as
  they are, in the same body.
- Only open edges (a surface body's) are sewn. Several bodies none of
  which is sewn to another, one of them closed (a solid, or a surface
  without open edges), fail with `the bodies share no open edges to sew;
  to join solids use Combine` (`KernelError::STITCH_NOTHING_SEWN`), and the
  bodies stay as they were: solids that touch or overlap, or a solid and a
  surface body that meet nowhere, are refused, not given as one body of a
  solid and pieces it does not touch. Solids are joined by `combine` with
  `"operation": "join"`.
- One body alone is no refusal, and neither are surface bodies alone whose
  edges meet nowhere (farther apart than the tolerance): they become one
  surface body of their pieces, which a design may sew to other faces with
  a later stitch.
- `keep_appearances` (default false, left out when false; the panel's
  Keep Appearances): the faces of the bodies sewn into the
  first keep their looks ([Faces that keep their tools'
  appearances](solid-features.md#faces-that-keep-their-tools-appearances)).
- Refused when added: no bodies (`no bodies to stitch selected`), a body
  twice (`body … is listed more than once`), a negative tolerance (`the
  stitch tolerance must not be negative, got …`).
- The `.solidcraft` import maps SolidCraft's stitches onto it.

Tests: `core/model/src/surface_tests.rs`, `geometry/tests/test_surfaces.cpp`
(`geometry.surfaces`: an open box of five patches stitched, the stitch
tolerance (plates it cannot sew gathered into one body), two solids that
touch or overlap and a solid with a plate it does not meet refused), the
`.solidcraft` test design `patch-stitch-thicken` (`cli.import_solidcraft`),
and `cli.stitch_solids_reported` (`tools/cli/stitch-solids-reported-test.cmake`,
a reported design under `MITCAD_MITCAD_REPORTED`,
skipped without it: its Stitch of four patterned surface lofts that meet
only at corner points gathers them, its Stitch of three solids fails naming
Combine, Combine Join makes them one body and a 5 mm Fillet rounds the
junction).
