{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "cam_auto_bottom",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/cam_auto_bottom.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/cam_auto_bottom.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Upstream example (not replay-verified)

```json
{
  "operation": {
    "kind": {
      "type": "pocket"
    },
    "tool": 1
  },
  "query": "cam_auto_bottom",
  "setup": 1
}
```

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_auto_bottom` | `setup` (id or name), `operation` (its fields as `cam_operation_add` takes them, `kind` needed; with `edited`, the changes as `cam_operation_edit` takes them), `edited` (the id of the saved operation the fields change; a new operation when left out) | `{resolved_bottom, bottom_source}` (work Z in mm; `explicit`, `picked_floor`, `blind_hole`, `stock_cutout` or `legacy_stock_bottom`, the last with the saved operation's `warnings`); `{error}` when the picks do not establish a depth (the same words as Generate's); `{}` for other operations and on a lathe. Refused: an unknown setup or operation, a new operation without `kind` ([Automatic Bottom](#automatic-bottom-of-a-milling-contour-and-drill)) |

### CAM: an operation's fields > Automatic Bottom of a milling Contour and Drill

**Before an operation is kept:** `cam_auto_bottom` gives the depth a
milling Contour or Drill cuts to with its Bottom left empty, as Generate,
the toolpath preview and the post resolve it, for an operation that is
not added or changed yet; the operation panels show the same depth in the
empty Bottom field, read with `cam_operation_auto`. Nothing is changed.

Code: `core/model-cam/src/document/cam/depths.rs` (`cam_contour_bottom`,
`cam_auto_bottom_json`, `cam_auto_bottom`), `core/model-api/src/cam.rs`
(`AutoBottomQuery`). Tests: `core.model.cam` (`auto_bottom_tests.rs`: the
query on the plate before each operation is added, a saved operation
before and after its opt-in), `cli.cam_auto_bottom`
(`tools/cli/cam-auto-bottom-test.py`: the plate on the geometry kernel,
the deepest posted Z of each operation, the query's answers, an explicit
Drill Bottom through the plate, and Contours on picked edges) and
`tools/ui-cam-auto-bottom-test.sh` (the Contour panel's Bottom,
Generate's message and a saved operation's opt-in).

#### CAM: an operation's fields > Automatic Bottom of a milling Contour and Drill > Auto Bottom of a contour on picked edges

A milling Contour with side `inside` or `outside`, every input of kind
`edges` (closed outlines or open ones), an empty `depths.bottom` and
`auto_bottom_from_selection: true` resolves its Bottom from the opening
beside the edges, the same in `cam_generate`, the toolpath queries,
`cam_auto_bottom` and `cam_operation_auto` (one function):

- The outlines are looked at in several places along each piece (one per
  5 mm, 3 to 12 a piece; the middle of each piece only when the outlines
  have more than 64 pieces). At each place a vertical line 0.05 mm to
  either side of the outline, from 0.05 mm above the edge down to below
  the stock, is crossed with every picked body, each placed by its
  occurrence in the setup's work coordinates (a placement that is not a
  rigid motion or a mirror is refused). A side is the part when it starts
  in material or meets it within 0.05 mm of the edge's height; else it is
  open, with the first material it meets as its floor, or none (through).

- One side open: its floor, which must be met at the same height 0.15 mm
  from the edge too (level; a fillet or slope at the wall's foot is
  refused), gives `picked_floor`; an opening through gives the stock's
  bottom, `stock_cutout`. The open side must be the one the contour cuts
  (inside the outline for `inside`, outside for `outside`), else "The
  opening beside the picked edges is on the other side of the contour.
  Choose the other side, or set Bottom explicitly for this selection."

- The part on both sides (the lower edge of a wall, on a floor): the
  edge's own height, `picked_floor`.

- Every place must give the same depth (within 1e-6 mm), below the cut's
  top and not below the stock's bottom; the source is `stock_cutout` when
  all places cut through, else `picked_floor`. Otherwise, and when both
  sides are open: "Auto Bottom finds no single depth under the picked
  edges. Set Bottom explicitly for this selection."

- An open outline (one edge or an open chain) has no inside: cut
  `outside`, the tool runs on its side away from the part, the opening's,
  and takes the depth there; cut `inside`, it runs on the part's side and
  is refused with the other-side message. Each outline is checked on the
  side it is cut on, a flipped one (`flipped_outlines`) on its flipped
  side; a lone outline's own side decides, so a flipped exterior is no
  cut-out.

- On the Line, faces, sketch picks and mixed picks follow the general
  rules above; an explicit Bottom, the Drill's rule and saved operations
  without `auto_bottom_from_selection` are not affected.
