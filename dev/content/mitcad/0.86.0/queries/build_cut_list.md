{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "build_cut_list",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/build_cut_list.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/build_cut_list.json)

BUILD: profile assemblies \> Queries

## Native reference text

BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_cut_list` | `kerf` (optional, default 3 mm) | `rows`, one per group of identical results (source, row, length, ends, machining and own features the same): `source`, `designation`, `supplier`, `part_number`, `config`, `length` (the part's length, its long point: the body's length on the long side of its angled ends, mitcad#443), `ends` (`a`, `b`: `{angle, tilt}` or null), `machining` (`{at, diameter, depth, thread, connector}`: holes from connectors, and the part's own, `connector` null), `features` (how many own features the part has: holes, cuts), `quantity`, `mass` (each, kg; a section of a typed size, mitcad#1328: the value of its build block's `area_parameter`, the source's parameter of its area in the part's combination, times the density and the length), `components`, and for a section of a typed size `size` (its options' values but the length, `B 76.2, T 4.8`: its rows and stock apart from its source's other sizes). `stock`: per source and row (and typed size, whose `designation` is the source's name with its `size` in parentheses), cut from its longest stock length, `{"source", "designation", "stock_length", "pieces": [lengths in cutting order], "bars" (where each stock piece's cuts end in `pieces`), "needed", "offcut", "too_long"}`, longest pieces first into the first stock piece they fit (a kerf after each). `kerf`. `other`: the parts list's rows for everything else |

### Weld > The `welds` query

`parts_list` and `build_cut_list` take `"welds": true`: their answers then
carry the same rows as `welds` beside their own (the Bill of Materials'
and the cut list's exports list the welds after their tables).

## Panels in the cut list and wood grain

The cut list lists BUILD panels as they are cut (mitcad#2604, steps 4 and
5; `core/model-build/src/wood_list.rs`): `build_cut_list` answers
`sheets`, one row per group of identical panels, and `sheet_totals`; the
panels are no longer among `other` (the parts list still lists them).
The woods and wood-based panels themselves (species, plywood, MDF, their
densities and looks) are the material library's (mitcad#1552).

## Gear Drive: housing, lists, edit in place and the worm drive

**The lists.** Each component placed in a drive's component (its gears,
the carrier, the rack, the housing) has `gear_drive` (`component`,
`name`: the drive's) in the `parts_list` query's rows, in every view,
and so in the Cut List's `other` rows (`build_cut_list`); the structured
view lists them under the drive's component. The drive's own row has
none.

## Rough sizes and costs in the cut list

Step 5 of mitcad#2604: `build_cut_list` (commands-2.md, *Lists*) takes
two more fields; without them it answers exactly as before.

```json
{"query": "build_cut_list", "allowance": {"length": 50, "width": 10, "thickness": 2},
 "prices": [{"per": "m2", "price": 10}, {"source": "S1", "per": "m3", "price": 450}, {"per": "m", "price": 3}]}
```

The sheets' and timber rows' volume and board feet were there already
(*Panels in the cut list and wood grain*). The parts library also gains
an MDF sheet (`mdf`, 3 to 30 mm, 1220 x 2440, 1220 x 2800 and 2070 x
2800 sheets; docs/libraries.md) beside its plywood, OSB and chipboard.

## Wood grain in the view and edge banding

Code: `EdgeBandingInput`, `edge_banding_of` (`core/model-build/src/place.rs`),
`SheetRow` (`core/model-build/src/wood_list.rs`), `build_cut_list` and
`build_parts` (`core/model-api/src/build.rs`), the MCP schema
(`core/mcp/src/schemas/build.rs`). The application's side:
[app/COMMANDS.md](../../../app/COMMANDS.md), "A panel's grain in the view,
its Grain and Edge Banding". Tests:
`core/model-tests/build-timber/src/panel_joint_tests.rs`
(`the_bodies_query_gives_a_panels_own_grain_for_the_view`,
`edge_banding_gives_the_size_to_cut_and_the_bands_length`),
`grain.rs`'s `a_panels_own_grain_runs_its_way_on_the_faces_along_it`,
`wood_list.rs`'s `edge_banding_gives_the_size_to_cut_and_the_bands_length`,
`cli.build_panel_grain`, `app.unit`'s `grainProjectionTests`.

### BUILD: profile assemblies > Commands

- Every cut (`new`, `existing`, `shared`, the Ends command's and
  `build_edit`'s `ends`) keeps the part's length as its long point
  (*Ends* of the derived part): a mitred part never reaches past its
  length, and `build_cut_list`'s `length` is the length the body has on
  its long side. Designs made before simply rebuild with this rule.

### BUILD: profile assemblies > End caps

- `build_cut_list` lists the plates apart, in `plates`: `designation`
  (`Plate 40 x 40 x 5`, a disc's `Plate D46.3 x 5`), `width`, `height`,
  `thickness`, `area` (mm²), `disc`, `material` (the members' species, if
  any), `quantity`, `mass` (each, kg, by the members' density),
  `components` and `members`; the caps are not among its `other` parts.
  The parts list (`parts_list`) gives each cap that designation, and the
  cap's body takes its member's material and look.

### BUILD: timber construction > Lists

`build_cut_list` (a design without timber answers exactly as before):

- With timber the answer adds `timber: true` and `totals`
  (`{running_metres, volume, mass}` over the timber rows), and every row
  adds `kind` (`timber` or null), `material` (`{species, finish, grade,
  density}`, the grade the part's own), `nominal` and `section`
  (`{width, height}`, mm; `nominal` adds `name`, the nominal size the
  member is sold by, when its part's `nominal` has one: lumber's `2x4`,
  mitcad#3210), `availability`, `running_metres` (length ×
  quantity / 1000) and `volume` (m³, the section's area × length ×
  quantity; the area W × T, a profiled board's `board.area`). A timber
  row's `mass` (each) is the density × the area × length.

- With profiled boards (*Profiled boards* below) the answer adds
  `profiled: true` and `totals.area`, and every row `profile`, `cover`
  and `area` (null for other rows).

- Rows are grouped by the grade too, and `machining` lists the joinery
  cuts after the holes: `{at: null, kind, size, with, diameter: null}`.

- `stock` is per source and configuration row (`config` in the entry when
  the source has rows). A timber entry adds `stock_lengths`: each stock
  piece's length, the shortest of the source's stock lengths that holds
  its cuts (first fit of the longest pieces into the longest stock, then
  each piece shortened).

- `build_parts` adds to each part `kind` (`timber` or null), `grade`,
  `set` (the lead's component or null), `spacing` (the lead's: the
  definition and `count`), `cuts` (`{kind, with, junction, size}`), and
  `board` (a profiled board's `{profile, cover, joined}`, else null).

- `build_junctions` adds `wood` to a junction whose members are both
  timber: `{through, into, thickness, max_diameter, sections}` (the member a
  fastener goes through and the one it goes into, the thickness gone
  through, the largest diameter by the sizing rule, and `sections`
  `{"a": [W, T], "b": [W, T]}` for the pickers).

- `build_place`, `build_edit` take `grade` (text; null clears): the
  part's own grade, else its row's `material.grade`.
