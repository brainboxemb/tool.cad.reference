{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sheet_rules",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/sheet_rules.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/sheet_rules.json)

Feature definitions \> sheet\_rules

## Native reference text

### sheet_rules

Sheet Rules: the fabrication values of sheet-metal bodies. A
[`sheet_face`](#sheet_face) (and every sheet feature after it) refers to an
earlier rules feature; rules features may be shared across components, and
editing shared rules changes all of their consumers. Rules use ordinary
numeric or named parameter inputs; `allowance.k` is dimensionless, all other
rule values below are lengths.

```json
{"cmd": "add_feature","def":{"type":"sheet_rules","thickness":1,
 "bend_radius":2,"allowance":{"type":"k_factor","k":0.4},
 "reference_side":"front","bend_relief":{"type":"round","width":1,"depth":3},
 "corner_relief":{"type":"rectangular","width":1,"depth":3}}}
```

| Field | Meaning |
|---|---|
| `thickness` | The sheet's thickness. |
| `bend_radius` | The inside radius of bends that do not give their own. |
| `allowance` | How bends develop: one of the [allowance methods](#allowance-methods), `k_factor` (`{"type": "k_factor", "k": …}`: the neutral surface `k` of the thickness from the inside), `bend_allowance`, `bend_deduction`, `crease_table`, `kerf_bend`, `bend_table` or `equation` ([Rules: bend table and unfold equation](#rules-bend-table-and-unfold-equation)). |
| `reference_side` | `front` or `back`: with `front` a Face's material runs from sketch offset 0 to `+thickness`, with `back` from `-thickness` to 0 along the sketch normal (a Face's `thickness_side` may change it per Face). |
| `bend_relief` | `{"type", "width", "depth"}` with `rectangular`, `round` or `slit` (Tear: no material removed, its width and depth may be 0); used where a flange, bend or fold ends inside the sheet ([Bend reliefs](#bend-reliefs)). |
| `corner_relief` | `{"type", "width", "depth"}` with `rectangular`, `round` or `tear` (not `slit`); supplies the Corner Relief feature when that has no override, and the relief a Flange cuts by itself where its bend meets another bend at a corner. Corner relief uses `width` for the rectangular and round shapes; `depth` is kept in the definition (it must still be a length above the tolerance). |
| `flange_corner_relief` | Optional `true` or `false`: whether a Flange whose bend meets another bend at a corner cuts `corner_relief` there ([`sheet_corner_relief`](#sheet_corner_relief)). |
| `process` | Optional: `metal`, `board` or `laser_sheet`; left out, the component's material decides ([Sheet process profiles](#sheet-process-profiles)). |
| `kerf` | Optional: the cutting beam's width, mm, at least 0, default 0 ([Sheet process profiles](#sheet-process-profiles)). |
| `flute` | Optional: the board's flute, for a crease table. |
| `standard_box` | Optional: the options of the standard box the rules were made for ([`add_standard_box`](#add_standard_box)). |
| `manufacturing` | Optional: what the shop can cut and bend, for the Manufacturing Check ([Limits for the Manufacturing Check](#limits-for-the-manufacturing-check)). |

Values: lengths must be finite and exceed the modelling tolerance, `1e-7 mm`;
K must be finite in `[0,1]`; `kerf` and a `slit` bend relief's width and depth
may be 0. The rule slots are `thickness`, `bend_radius`, `allowance.k`,
`allowance.allowance`, `allowance.deduction`,
`allowance.rows[i].thickness|allowance|deduction`,
`allowance.slit_length|gap|pitch|slit_width`, `kerf` and the reliefs'
`width` and `depth` (K unitless, the rest lengths). A wrong value fails with
`invalid sheet rule <slot>: <value>`; a Rectangular or Round bend relief
without a size fails in words ([Bend reliefs](#bend-reliefs)), and a `slit` as
the corner relief with `A corner relief is Rectangular, Round or Tear: the
slit of a bend relief's Tear does not relieve a corner.` A `tear` bend relief
is the rectangular slot of designs saved with it; commands refuse it for a
relief they set ([Bend reliefs](#bend-reliefs)).

`flange_corner_relief`: `add_feature` and `edit_feature` of `sheet_rules` set
it to true unless the definition gives `false`. Rules saved without it keep
their flange corners without that relief until the rules are edited. A Flange
cuts the rules' corner relief at its corners with other bends only while it is
true, and only when the rules' process is metal (or left out); the relief
follows rule edits on recompute ([`sheet_corner_relief`](#sheet_corner_relief)).
Imported designs set it to false and keep the file's corners. The walls of a
flange on several edges still meet by their miters and corner gaps.

Rules make no geometry of their own; a Face's `rules` may also be an inline
rules definition, which adds the rules feature with the Face
([`sheet_face`](#sheet_face)).

The `sheet_rules` query gives the rules at the marker:

```json
{"query": "sheet_rules","feature":"F2"}
```

It returns `{feature, status, version, rules}` with the resolved numeric
rules (`status` `valid`, `version` hex); an unavailable rule returns
`{feature, status: "unavailable"}`. Omitting `feature` returns every available
rule output as an array. It is part of MCP's read-only query interface.

Code: `core/model/src/features/sheet.rs` (`SheetRulesDef`, `validate`),
`crate::sheet::rules_query` (`core/model/src/sheet.rs`).

#### Rules: bend table and unfold equation

Two allowance methods of `sheet_rules` (and of a fold's own `allowance` on
`sheet_flange`, `sheet_bend` and `sheet_fold`), beside those of the
[allowance methods](#allowance-methods). Each gives a fold its flat length `A`
at the fold's own angle; the fold engine takes the effective K-factor
`(A / |angle| - r) / t` from it, as for every method, so the Flat Pattern, its
DXF, `export_bend_table` (its `k_factor` and `allowance_mm` columns) and a
drawing's flat pattern view follow the chosen method. The
[`sheet_bodies`](#sheet_bodies) query names it in `allowance`, and the
browser's rules row says "bend table" or "unfold equation".

```json
{"type":"bend_table","values":"allowance","rows":[
  {"thickness":2,"radius":0.5,"angle_deg":90,"value":2.5},
  {"thickness":2,"radius":0.5,"angle_deg":135,"value":3.6}]}
{"type":"bend_table","preset":"steel"}
{"type":"bend_table","csv":"thickness_mm,radius_mm,angle_deg,allowance_mm\n2,0.5,90,2.5\n"}
{"type":"equation","expression":"angle * (radius + 0.44 * thickness)"}
```

**Bend table.** `rows` hold plain numbers, not parameters: `thickness` and
`radius` (the inside radius) in mm, `angle_deg` the bend angle in degrees (90
for a right angle, without a sign), and `value`. `values` is `allowance` (the
default, left out when written: the flat length of the fold) or `deduction`
(the allowance is `2 (r + t) tan(angle / 2) - value`, for folds below 180°). A
fold takes the rows' value as follows, the thickness first, then the radius,
then the angle: rows whose key is the fold's (within 1e-6) narrow the table to
them; else the rows of the nearest key below and above are both taken and the
value is linear between them. So a fold that is a row gets that row's value
exactly. A fold outside the rows is refused in words, naming the range it
misses ("the bend table does not reach a fold of 2 mm sheet with an inside
radius of 0.5 mm bent 90°: its inside radii for 2 mm sheet run from 1 to 4
mm"). The rules check their own thickness and bend radius at 90° (within the
rows' angles) and warn with that message; the features whose folds miss the
table fail with it.

A command may give, in place of `rows`:

- `preset`: a table MitCad ships, `steel`, `stainless_steel` or `aluminium`.
  Its rows are copied into the rules when the command runs, so a later
  version's tables do not change a saved design; `preset` stays as the table's
  name while the rows are the shipped ones, and is dropped when other rows are
  given. The shipped tables are allowances at 5°, 90° and 180° by the
  correction factor of DIN 6935 (neutral surface at `k t / 2` from the inside,
  `k = 0.65 + 0.5 lg(r / t)`, 1 from `r / t = 5`), to three decimals, over
  usual thicknesses (0.5 to 6 mm) and inside radii (0.5 to 8 mm): starting
  values to replace with measured ones.
- `csv`: a table's CSV text (the import). The header names the columns
  `thickness`, `radius`, `angle` and one of `allowance` and `deduction` (any
  order and case, `_mm`, `_deg`, ` (mm)` or ` (deg)` after the name allowed); a
  line per row; commas, semicolons or tabs between cells (with semicolons or
  tabs a decimal comma is read); empty lines and lines starting with `#`
  skipped. The text is read into `rows` and `values` and not kept. A cell that
  is not a number is refused with its line ("line 3 of the bend table's CSV
  text has no radius"). A saved definition that still holds `csv` fails with
  `the bend table's CSV text has not been read into rows: enter the table
  again`.

The rows are checked when the command runs and when the rules evaluate: at
least one; finite numbers; thickness above 0, radius 0 or more, angle above 0°
and below 360° (below 180° in a table of deductions); allowances above 0; no
two rows of one fold with different values. `Allowance::settle`
(`core/model/src/features/sheet.rs`), run by `Document::resolve` for every
command that adds or edits these features, does the reading and checking, so a
wrong table is refused when it is entered. The
[`sheet_bend_table`](#sheet_bend_table) query lists the shipped tables and
gives a table (the export).

**Unfold equation.** `expression` is an expression of the parameter language
([the expression rules](../../../expr/src/lib.rs)) with three names:
`thickness` and `radius` (lengths) and `angle` (the fold's angle, without its
sign). Its result is the fold's flat length: a length, an angle times a length
(an arc, so `angle * (radius + 0.44 * thickness)` is the K-factor 0.44
exactly), or a plain number in mm. It is checked when the command runs, by
evaluating it for a sample fold (2 mm sheet, 2 mm radius, 90°): an expression
that does not read, uses another name ("the unfold equation uses “thicknes”:
it may use thickness, radius and angle only") or gives no length is refused. A
fold for which it gives 0 or less is refused in words. Rolled (curved) faces
need a K-factor with either method.

**In the application.** Sheet Rules (and a Face's or Contour's own rules)
offer **Bend Table** and **Equation** under **Allowance**
([app/COMMANDS.md](../../../../app/COMMANDS-3.md#sheet-rules-bend-table-and-equation-mitcad3122)).

Code: `core/model-leaves/src/sheet/allowance_table.rs` (rows, interpolation, CSV,
shipped tables, the equation), `core/model/src/features/sheet.rs`
(`Allowance::BendTable`, `Allowance::Equation`, `settle`, `fold_allowance`,
`sample_angle`), `core/model/src/document.rs` (`resolve`),
`app/commands/SheetCommands.cpp` (the panel). Tests:
`core/model-leaves/src/sheet/allowance_table_tests.rs` and
`core/model/src/features/sheet_allowance_tests.rs` (`core.model`),
`core/model-tests/sheet/src/sheet_bend_allowance_tests.rs` (mock kernel:
refusals when entered, presets, CSV, the query, the browser's method),
`tools/cli/tests/sheet_bend_table_equation.json` (ctest
`cli.sheet_bend_table_equation`, OCCT: a row's exact allowance, linear between
rows, a table of deductions, the shipped steel table, a fold outside the table,
an equation equal to the K-factor giving the K-factor's flat pattern, and the
K-factor's again after).



## Manufacturing check

**Limits** and where they come from (`source`: `given`, `sheet_rules`,
`plastic_rule`, `printer`, `nozzle`, `parameter`, `tool_libraries`,
`machine`, `material` or `default`):

| Method | Key | Without the caller's own |
|---|---|---|
| Sheet Metal | `hole_to_bend`, `hole_to_edge`, `smallest_hole`, `smallest_web` | the body's Sheet Rules ([Limits for the Manufacturing Check](sheet-metal.md#limits-for-the-manufacturing-check)), else 2, 1.5, 1 and 1 thicknesses |
| | `bend_radius` | the rules' bend radius |
| | `blank_width`, `blank_length`, `longest_bend` | the rules', else not checked |
| | `flange_ratio` | 2.5: a flange is at least so many thicknesses and the bend's setback high |
| Milling | `smallest_cutter`, `depth_to_diameter` | the end mills of the setup's machine, else of the tool libraries, each to its own reach; else 3 mm and 4 |
| | `hole_depth_ratio`, `setups` | 10, 3 |
| | `milled_wall` | 0.8 mm for a metal, 1.5 mm for plastics and wood |
| 3D Printing | `nozzle`, `overhang_angle` | the printer's nozzle, else 0.4 mm; 45 degrees from vertical |
| | `printed_wall`, `printed_hole`, `printed_gap` | from the nozzle; the gap as [`print_min_gap`](printing.md)'s |
| | `bed_height_ratio` | 8: a body is at most so many times as high as its contact with the bed is wide |
| Injection Molding | `smallest_draft`, `smallest_wall`, `largest_wall`, `nominal_wall` | the component's Plastic Rule, else the design's own, else 1 degree, 0.8 mm, 4 mm and the part's usual wall as measured |
| | `sink_ratio` | 1.5 times the walls round it |

## Sheet-metal bodies

A sheet-metal body is a solid with a sheet domain of its own: a rules
feature ([`sheet_rules`](#sheet_rules)) gives the fabrication values, a base
Face ([`sheet_face`](#sheet_face)) makes the first panels from sketch
regions, and the sheet features that follow (flanges, bends, folds, cuts,
corners, Unfold and Refold, the Flat Pattern) change both the solid and the
domain. The domain holds the panels (planar charts, `{feature, slot}`
identities), the bends, the seams between them (ports) and the lineage of
every boundary curve. Shape and sheet domains are one evaluated result,
cache restoration included. Rules, Face and the folded operations are native
model features. Production Unfold/Refold, Flat Pattern, Sheet Cut and DXF
follow [the sheet-metal contract](../../../../docs/sheet-metal.md).

#### Sheet-metal bodies > Bend reliefs

A bend that ends inside material gets a bend relief at that end, outside the
bend's axial interval, opening through the moving side to its free boundary.
A feature's explicit `relief` overrides the complete `bend_relief` rule of its
sheet rules ([`sheet_rules`](#sheet_rules)). `width` is the actual positive
clearance; `depth` is the penetration behind the stationary tangent line.

### Feature definitions > sheet_face

Face: the base face of a sheet-metal body. A `sheet_face` refers to an earlier
[`sheet_rules`](#sheet_rules) feature and closed regions of one sketch in its
owning component; without `body` it makes bodies of its own and does not join
existing solids. A base Face makes no bend or relief.

#### Feature definitions > sheet_face > Face: rules of its own

In `add_feature` and its `preview`, a `sheet_face` whose `rules` is a rules
definition (`type` `sheet_rules` may be left out) adds a `sheet_rules` feature
just before the Face and the Face using it: one undo step named after the Face
(`Add SheetFace1`), one recompute, the Face's `uid` and `name` and the rules'
`rules` uid in the answer. The preview evaluates both on a copy and reports the
Face. A saved Face always refers to its rules by uid; `edit_feature` takes no
inline rules (editing the rules is editing their feature, which every Face
using them follows).

### Feature definitions > sheet_contour

Contour Flange without an edge: a new sheet bent along an open chain of
sketch lines. The Contour Flange command (Sheet Parts › Create, after Flange)
makes a `sheet_contour` when no edge is picked; on an edge of an existing
sheet the same section is a [sheet_contour_flange](#sheet_contour_flange) on
that sheet. It has `add_feature` and `edit_feature`, ordinary parameters,
preview, Undo and persistence. Its rules are taken as a Face takes them
([sheet_face](#sheet_face)): a `sheet_rules` uid, or the rules' definition
inline (a `sheet_rules` feature is added just before it in the same undo
step). The geometry and its conventions are in
[docs/sheet-metal.md](../../../../docs/sheet-metal.md#implementation-notes-mitcad461).

| Field | Meaning |
|---|---|
| `rules` | The `sheet_rules` feature (or its definition inline, above). |
| `sketch`, `curves` | Sketch lines joined end to end, in the order the chain runs: the first line runs away from the second; a single line runs from its start. A line touching none of the chain before it starts a further chain (below). An arc between two lines is the bend there ([Arcs in a Contour Flange's chain](#arcs-in-a-contour-flanges-chain)). |
| `width` | The sheet's extent along the sketch's normal (against it with `reverse`); with `symmetric`, its whole width. Above 0. |
| `side` | `right` (the default) or `left` of travel, seen from the sketch's front: the material's side of the chain; `center`: the lines are the sheet's middle (below). |
| `reverse` | The width runs against the sketch's normal (with `width2`, both widths turn). |
| `radius` | The bends' inside radius for this feature only (default: the rules'; the rules keep theirs). Above 0. |
| `width2` | Two Sides: the sheet also runs that far on the other side of the sketch plane, against `width`'s way; 0 or more. |
| `symmetric` | Symmetric: `width` is the whole width, split evenly about the sketch plane. Not with `width2`. |
| `new_component` | New Component (below). |
| `length`, `lines` | Measured: what the lines' lengths are, virtual sharp to virtual sharp or the finished straights ([Contour Flange by Tangent Length](#contour-flange-by-tangent-length)). |

### Feature definitions > sheet_contour_roll

Contour Roll (Sheet Parts › Create › Contour Roll): a rolled sheet made by
turning an open profile about an axis, or carrying it along a path: a
cylinder or cone segment, a ring with a flared or flanged edge, a bent
section (a U or L channel) rolled along a larger curve. A new sheet body
`<feature>.b0` of the rules `rules` (a `sheet_rules` feature, or its
definition inline as for [sheet_face](#sheet_face), made in the same undo
step), or, with `body`, part of an existing sheet (below).

### Feature definitions > sheet_lofted_flange

Lofted Flange: a sheet-metal transition made directly as sheet between two
sketch profiles (ducts, hoods, hoppers), with `add_feature` and
`edit_feature`, ordinary parameters, preview, Undo and persistence. Its rules
are a `sheet_rules` uid or the rules' definition inline, as a Face's. The
geometry and its conventions are in
[docs/sheet-metal.md](../../../../docs/sheet-metal.md#lofted-flange-mitcad2512).

### Feature definitions > sheet_convert

Convert to Sheet Metal: a body becomes a sheet of the rules, keeping its
uid. `face` is the first panel's front (slot 0), the material behind it; it
stays where it is. It takes its rules as a Face does: a `sheet_rules` uid,
or the rules' definition inline (a `sheet_rules` feature is then added just
before it in the same undo step). It is added and changed with
`add_feature` and `edit_feature`, takes ordinary parameters, previews,
undoes and is saved with the design; the geometry and its conventions are
in [docs/sheet-metal.md](../../../../docs/sheet-metal.md#implementation-notes-mitcad461).
The feature takes one of four routes, by the body and the fields given:

- with `bends`: the planar faces reached from `face` across the picked
  edges are the panels, each picked edge the virtual sharp of a bend
  ([Convert to Sheet Metal: a plate and picked bends](#convert-to-sheet-metal-a-plate-and-picked-bends));

- without `bends`, on a plate of the rules' thickness behind a planar face:
  the plate becomes one panel (same subsection);

- without `bends`, on a body that is no plate of the picked face: the bends
  the body has formed as cylindrical faces are found and kept
  ([Convert to Sheet Metal: across formed bends](#convert-to-sheet-metal-across-formed-bends)),
  walls that meet without a bend are ripped, hardware is set aside and
  countersunk holes are developed at one diameter
  ([Convert to Sheet Metal: walls that meet, items set aside and countersinks](#convert-to-sheet-metal-walls-that-meet-items-set-aside-and-countersinks));

- `face` on a cylinder or a cone, or `development` `triangulated`: the
  curved face is developed exactly
  ([Convert to Sheet Metal: cylindrical and conical faces](#convert-to-sheet-metal-cylindrical-and-conical-faces),
  [Convert to Sheet Metal: mitred gores and eccentric cones](#convert-to-sheet-metal-mitred-gores-and-eccentric-cones))
  or approximately
  ([Convert to Sheet Metal: approximate development by triangulation](#convert-to-sheet-metal-approximate-development-by-triangulation)).

```json
{"type":"sheet_convert","rules":"F1","body":"F5.b0","face":"F5:side(c1[c12,c4])",
 "bends":["E{F5:side(c1[c12,c4])|F5:side(c12[c10,c1])}"],"radius":3}
```

| Field | Meaning |
|---|---|
| `rules` | The sheet's rules: a `sheet_rules` uid, or the rules' definition inline. |
| `body` | The body converted; it keeps its uid. |
| `face` | The first panel's front (slot 0): a planar face, or a cylindrical or conical one (or a surface within 1e-6 mm of one). |
| `bends` | Edges between two planar faces that become bends (none: no picked bends). |
| `radius` | The bends' inside radius in place of the rules'. |
| `rips` | Edges picked as rips; each must be an edge the conversion rips anyway (below). |
| `corner_gap` | The gap between the faces at a rip, and the strip left out where a closed curved face is opened; default the rules' thickness, above 0. |
| `miter` | How the faces meet at a rip: `bisect` (default), `earlier_runs_past` or `later_runs_past` (earlier and later in the order the faces are reached). |
| `development` | `exact` (default) or `triangulated`. |
| `triangles` | The triangles of a `triangulated` development: a whole number from 2 to 4000, default 64. |
| `faces` | Further faces developed with `face` by triangulation; refused without `triangulated`. |
| `countersinks` | The diameter a countersunk hole through the sheet is developed at, without `bends`: `smallest` (default) or `largest`. |

### Insert Sheet Parts > The Sheet Rules Library

**Files.** One JSON file per item in `sheet-rules/` of the user's library
folder (`MITCAD_PRINT_LIBRARY_DIR` or the one the application sets) and in
`print-library/sheet-rules/` of the project:

- `rules` has every field of a `sheet_rules` definition as fixed numbers in
  mm. A bend table is its rows, a shipped table's too, never a path.

**Choosing library rules.** The `rules` a sheet feature is added with (those
that take new rules inline: `sheet_face`, a sheet of its own from
`sheet_contour_flange`, `sheet_contour_roll`, `sheet_lofted_flange`,
`sheet_bump_bend` and `sheet_convert`) and a `sheet_rules` definition itself
may name them:

```json
{"cmd": "add_feature", "def": {"type": "sheet_face",
 "profiles": [{"sketch": "F1", "region": "r{…}"}],
 "rules": {"library_rules": {"library": "user", "id": "t0123456789ab",
                             "project": "<project folder>"}}}}
```

Such a command is of the file IO class. The model adds a `sheet_rules`
feature with a full copy before the feature, in its undo step, named as the
library's rules (`Shop 1.5 (2)` when the design has that name); for a
`sheet_rules` definition the query `default_feature_name` says that name
beforehand ([The name a feature takes by
default](core.md#the-name-a-feature-takes-by-default)). `library_rules` gives every value, so other fields
beside it are refused; `project` is needed only for `project`. The copy
keeps where it came from:

```json
"origin": {"library": "user", "id": "t0123456789ab", "name": "Shop 1.5",
           "version": 1}
```

### Import and export > .f3d import with the timeline

Sheet metal comes in as the [.ipt import](#ipt-import)'s does (as
`sheet_rules`, `sheet_face`, `sheet_flange` and `sheet_cut`): base and
edge flanges as flanges, open and flat hems as `sheet_flange`s of 180
degrees, rolled hems as flanges past 180 degrees with no wall, and
teardrop, rope and double hems as flanges with that `hem` form
(`core/import/docs/f3d-sheet-metal.md`, *Sheet metal*).

#### Import and export > .ipt import > Sheet metal and light bulbs of an .ipt history

Sheet-metal faces, flanges on one edge and cuts through the sheet replay
as `sheet_rules` (named `Sheet rules <style>`, before the first face),
`sheet_face`, `sheet_flange` and `sheet_cut`.

### Panelize > Panelize's Sheet Parts

- **Its sheet rules.** When the Panelize is added or edited with
  `sheet_parts`, the document adds a `sheet_rules` feature right before
  it, in its component and the same undo step (defaults of new rules:
  bend radius 1 mm, K-factor 0.44, round reliefs 1 × 2 mm), and writes its
  uid into the Panelize's `rules`. The rules' `thickness` is the
  Panelize's own thickness parameter, so a change of either is a change of
  both (an edit of the Panelize puts it back when the rules were given
  another). Their `process` is left out, so the material decides it
  (wood and plastics a laser-cut sheet, metal metal; "Sheet process
  profiles"): the panels' own material (which they take from the body)
  first, then the rules' component's (`Document::sheet_process_of_rules`). An edit that leaves `rules` out keeps the rules it had; an
  edit to `sheet_parts` false removes them, unless another feature uses
  them. Code: `core/model/src/document/panelize.rs`
  (`sync_panel_rules`). Deleting the Panelize (`delete_feature`) deletes
  its rules too, unless a feature that stays uses them, in the same undo
  step; the reply's `deleted` lists them (`DocState::panel_rules_going`). The Sheet Rules panel opened on them
  shows Process **From Material** (rules without a `process`), and OK
  without a change sends them back without one.
