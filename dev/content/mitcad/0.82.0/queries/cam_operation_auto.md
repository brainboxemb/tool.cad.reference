{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "cam_operation_auto",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/cam_operation_auto.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/cam_operation_auto.json)

CAM: the values of a milling operation's empty fields

## Native reference text

CAM: the values of a milling operation's empty fields

| Query | Fields | Result |
|---|---|---|
| `cam_operation_auto` | `setup` (id or name), `operation` (the id of the operation edited; a new one when left out), `changes` (the fields of `cam_operation_add`'s `operation`, a new one's with `kind` and `tool`; of `cam_operation_edit` for an edited one) | `values`: `{field: entry}` for the fields that can be worked out now |

## CAM: the Auto Bottom of an operation before it is kept

The `cam_auto_bottom` query gives the depth a milling Contour or Drill
cuts to with its Bottom left empty, as Generate, the toolpath preview and
the post resolve it (see "Automatic bottom for milling Contour and Drill"
in the CAM section), for an operation that is not added or changed yet:
the operation panels show the same depth in the empty Bottom field, read
with `cam_operation_auto` (mitcad#2813, below). Nothing is changed.

## CAM: the values of a milling operation's empty fields

The query `cam_operation_auto` gives the values a milling operation takes
for its empty fields, before anything is generated; the operation panels
show them as their Auto values. They are worked out by the code the
toolpath is computed with, so Generate, the toolpath preview and the
post cut with them. The design is unchanged.

```json
{"query": "cam_operation_auto", "setup": 1,
 "changes": {"kind": {"type": "pocket"}, "tool": 1,
             "inputs": [{"kind": "face", "body": "F1.b0", "face": "F2:bottom"}]}}
```

An entry is `{value, source}` in millimetres (work Z for the heights and
depths, millimetres per minute for the feeds, rpm for the spindle speed);
`source` is `set` for a value the operation sets. The fields and the
sources of their empty values:

## Auto Bottom of a contour on picked edges

A milling Contour with side `inside` or `outside`, every input of kind
`edges` (closed outlines, and since mitcad#3351 open ones too), an empty
`depths.bottom` and
`auto_bottom_from_selection: true` resolves its Bottom from the opening
beside the edges, the same in `cam_generate`, the toolpath queries,
`cam_auto_bottom` and `cam_operation_auto` (one function):

- The outlines are looked at in several places along each piece (one
  per 5 mm, 3 to 12 a piece; the middle of each piece only when the
  outlines have more than 64 pieces). At each place a vertical line
  0.05 mm to either side of the outline, from 0.05 mm above the edge
  down to below the stock, is crossed with every picked body, each placed
  by its occurrence in the setup's work coordinates (a placement that
  is not a rigid motion or a mirror is refused). A side is the part
  when it starts in material or meets it within 0.05 mm of the edge's
  height; else it is open, with the first material it meets as its floor,
  or none (through).

- One side open: its floor, which must be met at the same height
  0.15 mm from the edge too (level; a fillet or slope at the wall's foot
  is refused), gives `picked_floor`; an opening through gives the stock's
  bottom, `stock_cutout`. The open side must be the one the contour cuts
  (inside the outline for `inside`, outside for `outside`), else "The
  opening beside the picked edges is on the other side of the contour.
  Choose the other side, or set Bottom explicitly for this selection."

- The part on both sides (the lower edge of a wall, on a floor): the
  edge's own height, `picked_floor`.

- Every place must give the same depth (within 1e-6 mm), below the cut's
  top and not below the stock's bottom; the source is `stock_cutout`
  when all places cut through, else `picked_floor`. Otherwise, and when
  both sides are open: "Auto Bottom finds no single depth under the
  picked edges. Set Bottom explicitly for this selection."

- An open outline (one edge or an open chain, mitcad#3351, GitHub
  mitcad/Mitcad#1132) has no inside: cut `outside`, the tool runs on its
  side away from the part (GitHub mitcad/Mitcad#1027), the opening's, and
  takes the depth there; cut `inside`, it runs on the part's side and is
  refused with the other-side message. Each outline is checked on the side
  it is cut on, a flipped one (`flipped_outlines`, mitcad#3018) on its
  flipped side.
