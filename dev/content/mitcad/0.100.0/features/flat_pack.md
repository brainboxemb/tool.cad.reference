{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flat_pack",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/flat_pack.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/flat_pack.json)

Feature definitions \> flat\_pack

## Native reference text

### flat_pack

The six plates of a laser-cut box made from a box solid
(`core/model/src/features/flat_pack.rs`); [add_flat_pack](#add_flat_pack)
adds it with a cut sheet of its plates.

```json
{"type":"flat_pack","body":"F1.b0","thickness":6,"finger_width":15,"clearance":0.1}
```

- `body` must be a rectangular block along the component's axes (its
  volume that of its box); else it is refused ("Flat Pack takes a box: …").
  Its box is the outside of the flat pack, or with `inside` the room inside
  it.
- The plates are the bottom, the top, the front (smallest y), the back, the
  left (smallest x) and the right: the bodies `F<feature>.b0` to `.b5` in
  that order, each drawn to the outside of its edges, with
  [finger_joint](#finger_joint)'s plan at every edge (a corner of three
  plates kept by the first in that order). The block is removed.
- `finger_width` defaults to 2.5 times the thickness, `clearance` to 0.1 mm.
- A side not longer than twice the thickness is refused.

A Flat Pack is edited as any feature (`edit_feature`): its plates are made
again, and its cut sheet keeps its parts.

Tests: `cli.sheet_flat_pack` (OCCT).
