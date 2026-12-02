{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "cam_auto_bottom",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/cam_auto_bottom.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/cam_auto_bottom.json)

CAM: the Auto Bottom of an operation before it is kept

## Native reference text

CAM: the Auto Bottom of an operation before it is kept

| Query | Fields | Result |
|---|---|---|
| `cam_auto_bottom` | `setup` (id or name), `operation` (its fields as `cam_operation_add` takes them, `kind` needed; with `edited`, the changes as `cam_operation_edit` takes them), `edited` (the id of the saved operation the fields change; a new operation when left out) | `{resolved_bottom, bottom_source}` (work Z in mm; `explicit`, `picked_floor`, `blind_hole`, `stock_cutout` or `legacy_stock_bottom`, the last with the saved operation's `warnings`); `{error}` when the picks do not establish a depth (the same words as Generate's); `{}` for other operations and on a lathe. Refused: an unknown setup or operation, a new operation without `kind` |

## CAM: the Auto Bottom of an operation before it is kept

The `cam_auto_bottom` query gives the depth a milling Contour or Drill
cuts to with its Bottom left empty, as Generate, the toolpath preview and
the post resolve it (see "Automatic bottom for milling Contour and Drill"
in the CAM section), for an operation that is not added or changed yet:
the operation panels show the same depth in the empty Bottom field, read
with `cam_operation_auto` (mitcad#2813, below). Nothing is changed.

Code: `core/model/src/document/cam/depths.rs` (`cam_auto_bottom_json`,
`cam_auto_bottom`), `core/model-api/src/cam.rs` (`AutoBottomQuery`). Tests:
`core.model.cam` (`auto_bottom_tests.rs`: the query on the plate before
each operation is added, a saved operation before and after its opt-in),
`cli.cam_auto_bottom` (`tools/cli/cam-auto-bottom-test.py`: the plate on
the geometry kernel, the deepest posted Z of each operation, the query's
answers and an explicit Drill Bottom through the plate) and
`tools/ui-cam-auto-bottom-test.sh` (the Contour panel's Bottom, Generate's
message and a saved operation's opt-in).
