{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_cut_list",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/build_cut_list.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/build_cut_list.json)

BUILD: profile assemblies \> Queries

## Native reference text

BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_cut_list` | `kerf` (optional, default 3 mm), `allowance`, `prices` and `welds` ([The cut list](#the-cut-list)) | `rows`, one per group of identical results (source, row, length, ends, machining and own features the same): `source`, `designation`, `supplier`, `part_number`, `config`, `length` (the part's length, its long point: the body's length on the long side of its angled ends), `ends` (`a`, `b`: `{angle, tilt}` or null), `machining` (`{at, diameter, depth, thread, connector}`: holes from connectors, and the part's own, `connector` null; a hole's `place` and `own`, [Connections](#connections)), `codes` (how the ends are ordered with their holes, [Connections](#connections)), `features` (how many own features the part has: holes, cuts), `quantity`, `mass` (each, kg; a section of a typed size: the value of its build block's `area_parameter`, the source's parameter of its area in the part's combination, times the density and the length), `components`, and for a section of a typed size, or a part of a source with text options ([Text options of a placed part](#text-options-of-a-placed-part)), `size` (its options' values but the length, `B 76.2, T 4.8`: its rows and stock apart from its source's other sizes). `stock`: per source and row (and typed size, whose `designation` is the source's name with its `size` in parentheses), cut from its longest stock length, `{"source", "designation", "stock_length", "pieces": [lengths in cutting order], "bars" (where each stock piece's cuts end in `pieces`), "needed", "offcut", "too_long"}`, longest pieces first into the first stock piece they fit (a kerf after each). `kerf`. `sheets` and `sheet_totals` (the panels), `plates` (end caps' plates), and with timber, profiled boards, `allowance`, `prices` or `welds` the fields of [The cut list](#the-cut-list). `other`: the parts list's rows of everything not in `rows`, `sheets` or `plates`. `left_out`: each profile or panel it cannot list, empty when it lists them all, `{component, reason}`, the reason in words ([The source of a Build part](#the-source-of-a-build-part)) |

### Queries > welds

`parts_list` and `build_cut_list` take `"welds": true`: their answers then
carry the same rows as `welds` beside their own (the Bill of Materials' and
the cut list's exports list the welds after their tables).

### Gear Drive > The lists

Each component placed in a drive's component (its gears, the carrier,
the rack, the housing) has `gear_drive` (`component`, `name`: the
drive's) in the `parts_list` query's rows, in every view, and so in the
Cut List's `other` rows (`build_cut_list`); the structured view lists
them under the drive's component. The drive's own row has none.

### BUILD: profile assemblies > Commands

- Every cut (`new`, `existing`, `shared`, the Ends command's and
  `build_edit`'s `ends`) keeps the part's length as its long point
  (*Ends* of the derived part): a mitred part never reaches past its
  length, and `build_cut_list`'s `length` is the length the body has on
  its long side.

### BUILD: profile assemblies > The cut list

`build_cut_list` lists what BUILD placed as it is cut; its row in
[Queries](#queries) gives the fields of every answer. The fields below
for timber, profiled boards, rough sizes, costs and welds are added only
when the design has such parts or the query asks for them.

```json
{"query": "build_cut_list", "allowance": {"length": 50, "width": 10, "thickness": 2},
 "prices": [{"per": "m2", "price": 10}, {"source": "S1", "per": "m3", "price": 450}, {"per": "m", "price": 3}]}
```

The parts library has MDF sheets (`mdf`, 3 to 30 mm, 1220 x 2440,
1220 x 2800 and 2070 x 2800 sheets; docs/libraries.md) beside its
plywood, OSB and chipboard.

#### BUILD: profile assemblies > A part's automatic name > The standard a part is named by

A size can have a standard of several regions (`ISO 4014` and `JIS B 1180`;
the rows' `standards`, [docs/libraries.md](../../../../docs/libraries.md#standards-and-suppliers-of-rows)).
`standards_region` says by which of them a new part is named:

- The name is kept with the placed component, in its Build record:
  `"standard": {"name": "JIS B 1180", "region": "japan"}`, without `name`
  where the row had none. `designation` in `build_parts`, the component's
  name, `parts_list` (`designation`, `library.standard`) and `build_cut_list`
  follow it, on any computer. Parts of one size named by two standards are two
  rows of the cut list. A design without the field shows what it did.

### BUILD: profile assemblies > End caps

- `build_cut_list` lists the plates apart, in `plates`: `designation`
  (`Plate 40 x 40 x 5`, a disc's `Plate D46.3 x 5`), `width`, `height`,
  `thickness`, `area` (mm²), `disc`, `material` (the members' species, if
  any), `quantity`, `mass` (each, kg, by the members' density),
  `components` and `members`; the caps are not among its `other` parts.
  The parts list (`parts_list`) gives each cap that designation, and the
  cap's body takes its member's material and look.

## Panels in the cut list and wood grain

The cut list lists BUILD panels as they are cut
(`core/model-build/src/wood_list.rs`): `build_cut_list` answers
`sheets`, one row per group of identical panels, and `sheet_totals`; the
panels are not among `other` (the parts list lists them).
The woods and wood-based panels themselves (species, plywood, MDF, their
densities and looks) are the material library's.

### Panels in the cut list and wood grain > A panel's grain in the view and edge banding

Code: `EdgeBandingInput`, `edge_banding_of` (`core/model-build/src/place.rs`),
`SheetRow` (`core/model-build/src/wood_list.rs`), `build_cut_list` and
`build_parts` (`core/model-api/src/build.rs`), the MCP schema
(`core/mcp/src/schemas/build.rs`). The application's side:
[app/COMMANDS.md](../../../../app/COMMANDS.md), "A panel's grain in the view,
its Grain and Edge Banding". Tests:
`core/model-tests/build-timber/src/panel_joint_tests.rs`
(`a_bodys_own_grain_comes_before_its_panels`,
`edge_banding_gives_the_size_to_cut_and_the_bands_length`),
`grain.rs`'s `a_panels_own_grain_runs_its_way_on_the_faces_along_it`,
`planning_tests/wood_list.rs`'s
`edge_banding_gives_the_size_to_cut_and_the_bands_length`,
`cli.build_panel_grain`, `app.unit`'s `grainProjectionTests`.

## Text options of a placed part

- **Lists.** The designation writes an option's text for `{Size}`
  (`HEB 200 EN 10365, Steel S355J2, L=500`), in `build_parts`,
  `build_cut_list`, `parts_list` and the part's automatic name. A cut
  list row of such a part has `size` (`Size HEB 200, Material Steel
  S355J2`), and parts of other texts are other rows with stock of their
  own (`Beam (Size HEB 200, Material Steel S355J2)`). A timber member
  that its row names has `size` only with a text of its own. In
  `parts_list` each option's `value` in `options` is its text. The Build
  workspace's lists and their exports show these answers.

## Piping

**Lists.** A pipe's `designation` in `parts_list` gives its size, material
and cut length (`Press pipe 22, Stainless steel, 500 mm`): the library's
designation first, then what it does not say already. `build_cut_list` has a row for every pipe of its own size,
material and length, without stock.

## The source of a Build part

`build_cut_list` loses no profile and no panel without a word: one that it
cannot list (its derived part or its source is gone, or the source is not
cut to length) is in `left_out` with its `component` and the `reason`.

## Frame plates

`build_parts` gives a plate its `frame_plate` (as the query's entries) and
its `designation`, a member its `frame_plates` (`{"a", "b"}`: the base or
end plate there). `build_cut_list` lists the plates in `plates` with the
end caps, equal ones in one row: `designation`, `width`, `height`,
`thickness`, `area`, `holes` (`4 x 14 mm`), `material`, `mass`,
`quantity`, `frame` (true for these, false for an end cap's); a member's bolt holes are in its row's machining, and a member
cut to a level plate has `level` (`{"a", "b"}`, radians) and the length to
saw, its longest side. A plate goes on a cut sheet by its body like any
other plate, with its holes.

## Copes

`build_end_meets` gives each end its `cope`, null when it comes to no
member: `components` (what it is or would be cut to), `coped`, `gap`,
`angle` (between the two, radians) and `problem` (why it cannot be coped,
in words, else null); its joint's `condition` is then `cope`.
`build_parts` gives a member its `copes` (`{"a", "b"}`: `feature`, `to`,
`gap`, `angle`). `build_cut_list` gives a coped member's row `coped`
(`{"a", "b"}`: the angles, radians) and as its `length` the one to saw:
the longest side.

## Ends trimmed to a face

`build_parts` gives a profile with a trimmed end `trims` (`{"a", "b"}`: `to`
and `gap`, or null). `ends` there and in `build_cut_list` have `turn_angle`
(radians, about the profile's z from its +X tilt) for a cut that leans along
neither side of the section; `tilt` is then the nearest of the four. The cut
list's `length` of such a profile is the one to saw: its longest side.
