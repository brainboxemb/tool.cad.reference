{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_operations",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/cam_operations.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/cam_operations.json)

CAM: setups, operations and machines

## Native reference text

CAM: setups, operations and machines

| Query | Fields | Result |
|---|---|---|
| `cam_operations` | `setup` | `{setup, operations}` as above |

## CAM: the sub-spindle's body, its moving zones and a Z-only control

- **An operation on the main spindle after the sub-spindle's** (its
  first not suppressed one): `cam_generate` refuses it (`state`
  `failed`, `error` "It is on the main spindle after the sub-spindle's
  operations: move it before them.") and computes the others;
  `cam_setups` and `cam_operations` give it a `problem` with the same
  words; `cam_post` and `cam_simulate` refuse the setup with it
  ("Turn Facing 3: It is on the main spindle after …").

## CAM: each failed operation of a Generate marked

`cam_generate` keeps what it could not compute: an operation that fails
for its own reason (its tool not in the machine's tool library, nothing
to cut, a value it cannot use) is given by `cam_setups` and
`cam_operations` with `state` `failed` and its `error` in words, as long
as its inputs are what they were at that Generate (its fingerprint, see
**Out of date** in the CAM section). An edit or an undo that changes its
inputs leaves the failure behind (`out_of_date` or `not_generated`
again); one that brings them back brings it back, as Generate would fail
the same way. A later successful Generate clears it; Generate of one
setup changes only that setup's operations. Up to date and suppressed
operations keep their states. The failures are runtime state of the
open document (a side cache): not saved, not undone, not in the file.

## A Contour's outlines each on its own side

- **`flipped_outlines`** (`cam_operation_add`, `cam_operation_edit`;
  `cam_operations` lists it): the numbers of the flipped outlines,
  ascending, each once (given unsorted or twice, they are sorted and kept
  once); empty or left out: none, and the operation cuts as it did before
  this field existed (its toolpath, fingerprint and posted program
  unchanged). Refused: on another operation than a Contour or a 2D
  Chamfer ("Only a Contour's or a 2D Chamfer's outlines are flipped to
  their other side."), 0 ("Flipped outlines are numbered from 1."), in a
  lathe's live tool Contour ("Outlines are flipped to their other side
  only in a Contour or a 2D Chamfer on a mill."), and a number past the outlines ("A flipped outline is not one
  of the contour's outlines: take it out of Flipped Outlines.") when the
  operation is added, edited or moved and its outlines can be read, and
  by Generate (the outlines follow the design). With `side` `on` the
  flips are kept and not used: every outline is cut on its line.
