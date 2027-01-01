{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "split_for_bed",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/split_for_bed.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/split_for_bed.json)

Split for the print bed: split\_for\_bed

## Native reference text

## Split for the print bed: split_for_bed

A `split_for_bed` feature cuts a body larger than the printer's bed into
pieces with connectors (`connector`: `pins`, `dovetail` or `none`). Its
fields, defaults, cuts and messages are in
[split-for-bed.md](../../../../docs/split-for-bed.md).

```json
{"type": "split_for_bed", "body": "F2.b0", "plane": "F4", "points": [{"sketch": "F5", "point": "p1"}], "connector": "pins"}
```

- **At a plane.** With `plane` (a plane reference) it cuts the body once
  at that plane, also when the body fits the bed, and puts a connector of
  `connector` at each of `points` (point references, projected onto the
  plane); `flip` turns the connectors' direction, the plane's normal,
  round. A point without material around its connector is left out with a
  warning that marks it (a `point` place), never moved. Fields, defaults
  and messages: [split-for-bed.md, By
  Plane](../../../../docs/split-for-bed.md#by-plane-mitcad3779).
- **The body's print orientation.** The split lays the body on the bed by
  its [print orientation](#a-bodys-print-orientation) before it works out
  the cuts (the automatic ones and a cut at a `plane`), the bed's height
  and the connectors, and turns the pieces back into the body's place. A
  body without one splits as it lies in the design (−Z down). Each piece
  and pin without an orientation of its own takes the body's as a
  direction (a face by its outward normal in the body before the split),
  so the plates and the 3D print export lay them so; the `bodies` query
  lists it, and one set on a piece replaces it. Setting or clearing the
  body's orientation splits again.
- Tests: `core/model-tests/print/src/split_for_bed_tests.rs` (a board
  standing on its end cut by the bed's height, its pieces and pins taking
  its direction down; a top face's pieces with its normal as their direction).
