{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "kerf_cuts",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/kerf_cuts.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/kerf_cuts.json)

Kerf Cuts: \`kerf\_cuts\`

## Native reference text

Kerf Cuts: `kerf_cuts`

| Query | Fields | Result |
|---|---|---|
| `kerf_cuts` | `uid` (a Kerf Cuts feature), or `preview: true` for the previewed `add_feature` or `edit_feature` | `uid`, `name`, `status` and `error` (not with `preview`), and from the last evaluation, also of one whose cut failed after the layout: `count`, `kerf_width` (at the face), `included_angle_deg`, `per_side_deg`, `spacing` and `wood_between` (null for one kerf), `centers` (from the end), `gap_at_target` (how open each kerf still is at the target), `outside_radius`, `inside_radius`, `angle_deg`, `arc_length`, `thickness`, `depth`, `board_length` and `warnings`. Refused: `preview` with no Kerf Cuts being previewed (`no Kerf Cuts feature is being previewed`), a `uid` that is no Kerf Cuts (`F2 is not a Kerf Cuts feature`) |

## Kerf Cuts: `kerf_cuts`

**The `kerf_cuts` query, slanted.** Only when ψ > 0 (at ψ = 0 the answer is
exactly the one above): `kerf_angle_deg`, `hand`, `positions` (each kerf's
distance from the end square to the kerfs), `edge_offset`, and with a helix
`rise`, `turn_gap`, `helix_height`, `turns` and `board_length_used`.

## Bend Board: `bend_board`

**The bends.** `bends`, at least one (`Bend Board needs at least one Kerf
Cuts to bend`), each `{"kerf_cuts": <uid>, "amount": <value>}`:

- `kerf_cuts`: an earlier Kerf Cuts feature (`Box1 (F1) is not a Kerf Cuts
  feature`), listed once (`KerfCuts1 is listed more than once`), all of one
  board (`KerfCuts2 cuts another body than KerfCuts1: a Bend Board bends one
  board`), and not one an earlier Bend Board bends (`KerfCuts1 is already
  bent by BendBoard1: change its Amount there`). Of two Bend Boards of one
  Kerf Cuts, however they came about, the later one in the timeline fails with
  these words.

`{"query": "bend_board", "uid": "F3"}`, `{"query": "bend_board",
"preview": true}`:

- `bends`, one per Kerf Cuts in the order given: `kerf_cuts` (its uid),
  `amount` (per cent), `turned_deg` (the angle bent, `amount` of
  `target_deg`), `target_deg` (the Kerf Cuts' angle), `hinges` (its kerfs),
  `per_hinge_deg` (α), `opening` (how open each kerf still is at the face,
  `w − 2·p·tan(α / 2)` for a kerf `w` wide at the face pivoting `p` under
  it, 0 when that is less: closed) and `radius` (the
  circle through its pivot lines, `spacing / (2·sin(α / 2))`; null for one
  kerf or a flat board) and `other_way` (`true` only when this Kerf Cuts is
  on the face opposite to the first bend's, so its hinges turn the other
  way; no key otherwise);

- `hinges`, in order along the row: `at` (the pivot's distance from the
  first bend's From end, where the board is now, measured along its `x′`,
  square to its kerfs: for square kerfs along the board, for slanted ones
  the Kerf Cuts' `positions`, not the `centers` on the centre line) and
  `kerf_cuts`; only `at`, not the pivots nor the segments' motions, which
  the feature keeps with its result for later Bend Boards and switches;

### CNC library items and their places > The cutters of a design command

`{"query": "cam_cutters", "for": "dogbone"}` lists the tools whose sizes a
design command can take: `for` is `router_edge` (router bits), `kerf_cuts`
(flat, bull nose and ball end mills, V-bits and chamfer mills), `dogbone`
or `mortise_tenon` (flat end mills and straight router bits). The answer is
`{"groups": [{"place", "kind", "name", "tools": [{"cutter", "number",
"diameter", "flute_length", "shape"}]}]}`: `place` is `design`, `project`
or `user`, in that order, `kind` `machine` or `library`; `number` is null in
a tool library. A group without a suitable tool is left out. `design` false
leaves the design's machines out, `libraries` false the libraries (no file
is read then); `project` as above.

### CNC library items and their places > A feature's cutter

`router_edge`, `kerf_cuts`, `dogbone` and `mortise_tenon` take an optional
`cutter`, a row's `cutter` of `cam_cutters`: which tool the sizes were
copied from.
