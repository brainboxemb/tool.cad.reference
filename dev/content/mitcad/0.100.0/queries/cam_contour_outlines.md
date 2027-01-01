{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_contour_outlines",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_contour_outlines.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_contour_outlines.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_contour_outlines` | `setup` (id or name), `operation` (the id of the operation edited; a new one when left out), `changes` (the fields of `cam_operation_add`'s `operation`, a new one's with `kind`; of `cam_operation_edit` for an edited one), `flipped_for` (optional: the `inputs` the flipped outlines of `changes` are numbered for, when the picks changed since) | `outlines`: `[{number, closed, flipped, side, at, toward}]` in their order, `side` the one each is cut on, a closed one's `at` the point halfway along it and `toward` the unit direction from there to that side (an open one's too when its part side can be told), in model coordinates (the Contour panel's arrows); `flipped_outlines`: the operation's flips after the changes, carried by outline from `flipped_for`'s inputs (or, for an edit's changed `inputs` without `flipped_outlines`, from the saved operation's) onto the new ones; `outlines` empty on the line, for another operation and on a lathe; `error` in words when the outlines cannot be read, a flip cannot be carried or a flipped number is past the outlines. The design is unchanged ([a Contour's outlines](#a-contours-outlines-and-their-sides)) |

### CAM: Contour > A Contour's outlines and their sides

- **Numbering.** Beside the line a Contour's outlines are numbered from 1
  in one order: the outer outlines and the open ones of its `inputs`, in
  the order of the inputs (a face's outer loop; edges and sketch curves
  as their chains). `cam_contour_outlines` lists them in that order, and
  Generate cuts them so.

```json
{"query": "cam_contour_outlines", "setup": 1,
 "changes": {"kind": {"type": "contour", "side": "outside"}, "tool": 1,
   "inputs": [{"kind": "edges", "body": 1, "edges": ["E1"]}],
   "flipped_outlines": [2]}}
```

The Contour panel's **Flipped Outlines** (shown with Side Outside or
Inside) holds the numbers as text ("2, 3"); an arrow halfway along each
closed outline, and each open one whose part side can be told, in the
view points to the side it is cut on, and a click on it flips that outline
(its number in or out of the text). When the panel's picks change, it
asks `cam_contour_outlines` with `flipped_for` and takes the carried
numbers, so that the flips stay on their outlines. On the Line there are
no arrows, and OK saves no flips.

### CAM: Contour > A Contour beside an open outline

- **Flipped:** an open outline in `flipped_outlines` is cut on the other
  side (an Outside Contour cuts it on the part's side).
  `cam_contour_outlines` gives an open outline's `at` and `toward` too,
  halfway along it toward the side it is cut on, when its part side can be
  told (none when it cannot), so that the panel's arrows flip open
  outlines as well.

## CAM: 2D Chamfer

**Along a sloped edge chain.** A 2D Chamfer's `edges` inputs may chain
into an outline whose height varies along it (a wall's top edge up a
ramp): the chamfer mill runs beside it at every point at that point's
height, the chamfer as wide across the edge as asked (docs/cam.md
"Operations", "Along a sloped edge chain"). The operation's fields are
those of a level one, and `cam_generate`, `cam_toolpaths`,
`cam_simulate`, `cam_post` and `cam_contour_outlines` (the arrow at the
chain's height halfway along its longest segment) take it as they take a
level one.
