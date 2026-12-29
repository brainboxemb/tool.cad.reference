{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "sheet_state",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/sheet_state.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/sheet_state.json)

Queries \> sheet\_state

## Native reference text

### sheet_state

```json
{"query": "sheet_state","body":"F3.b0"}
```

One sheet body's state at the marker: the state's `schema` and `algorithm`
version numbers, `body`, `owner`, `status`, hex
`version` and `shape_generation`, `rules`, `rules_version`, the reference-frame
`panels` projection, the authoritative `charts`, `bends`, `joins`, `opened`
and curve `lineage`, `invalidated`, `blockers`, textual `diagnostics` and
`notices`, and when present `opened_panels`, `overlays`, `gaps` and
`approximation`. Omitting `body` returns an array of every current sheet entry.
A missing or unavailable body returns `{body, status: "unavailable"}`; a state
that does not match the body's geometry or owner adds the diagnostic `sheet
state does not match current geometry`.

- `panels`: each has `id: {feature, slot}`, a component-local sketch `frame`,
  and `region.loops`, each with named exact curve segments.
- `charts`: a tagged panel or bend domain id, exact bounded material curves
  and a plane or cylinder embedding. A plane's `front_to_back_sign` is
  `positive` or `negative`; it is independent of chart winding and stays
  explicit when a bend is opened by the geometry primitives. The developed
  chart of an opened bend keeps its chart coordinates: `u` along the neutral
  strip from its stationary-side tangent line (`u = 0`) to the moving side
  (`u = BA`), `v` along the axis.
- `bends`: a bend's `folded_embedding` is its cylinder while folded and, while
  it is open, the cylinder that refolding would build while holding its
  `u = 0` side. A kerf bend's record carries its slit lattice (`lattice`;
  [Kerf bends](#kerf-bends-living-hinges)).
- `opened`: each bend open in the evaluated sheet, with the Unfold that opened
  it (`by`) and its fixed panel (`stationary`).
- `opened_panels`: each curved panel an Unfold laid flat, `{"panel", "by",
  "folded"}`: the panel, the Unfold and the embedding it had, moved with the
  body (a Move, a copy) (`OpenedPanel` in
  `core/model-base/src/sheet_charts.rs`).
- `gaps`: the sheet's corner gaps, each with the two panels on either side
  (`panels`: the face that holds the kept material and the wall, or a corner's
  two walls), the corner's line in the folded sheet (`line`) and the gap
  (`width`). Convert to Sheet Metal records one at each rip (the rip's edge), a
  flange on several edges one at each corner between its walls (the line in
  the corner's bisecting plane along the walls from where their roots meet),
  and Corner Seam and an Extrude Join ripped from a wall record theirs. A later
  flange on several edges mitres its walls across a recorded gap (finding
  corners across it: [`sheet_flange`](#sheet_flange)), and the Flat Pattern
  develops the face with the gap. A state without `gaps` (saved by an older
  version) reads as one with none; such a design records them when it is
  recomputed, its geometry the same.
- `overlays`: the material changes the domains cannot hold, by `type`: a
  `change` (an ordinary fillet or chamfer, `{"feature", "type": "change",
  "placement", "removed"}`, [Ordinary features on a sheet
  body](#ordinary-features-on-a-sheet-body)), a `straight` Straight
  [`sheet_cut`](#sheet_cut) through a bend or an inclined panel, a `punch`
  ([`sheet_punch`](#sheet_punch)) and a `bead` ([`sheet_bead`](#sheet_bead)).
  Punch and bead overlays keep the developed form; a Straight cut's overlay
  and a `change` overlay block Unfold, Refold, Fold, Bend, Perforate and the
  Flat Pattern. An overlay carried to a copy of the body names the body it was
  made on as `source`.
- `status` is `valid`, `invalid` after an operation without a sheet adapter,
  or `blocked` when a failed operation kept geometry but stops it being used
  as valid material. Invalidity takes precedence when both causes exist;
  `blockers` still reports every responsible failed feature.
- `invalidated` names the first operation that took the sheet meaning away;
  later operations on the invalid body do not replace it.
- `diagnostics` are the messages of `invalidated` and the blockers; `notices`
  gives them with their levels: what invalidated the sheet an error, what
  blocks it a warning, each about its feature.

Feature previews additionally report `sheet_states` from the preview result;
querying the committed document does not publish the preview. It is part of
MCP's read-only query interface.

Code: `crate::sheet::state_query` (`core/model/src/sheet.rs`),
`Document::sheet_state_json` (`core/model/src/document/flat_patterns.rs`).


## Notices

- **Sheet metal.** The `sheet_state` query's `notices`: what invalidated
  the sheet an error, what blocks it a warning, each about its feature.

### Feature definitions > Mirrors and patterns of sheet metal bodies

A `mirror` or a pattern of bodies (`objects: {type: bodies}`) whose body
is a valid sheet metal body keeps the copies sheets
([docs/sheet-metal.md](../../../../docs/sheet-metal.md)):

- A sheet holding a fillet or chamfer overlay: the copy keeps the overlay,
  its change read from the body it was made on (the overlay's `source` in
  `sheet_state`, `"source": "F3.b0"`) and moved with the copy; a joined
  copy's overlay joins the sheet's.

- A join that no sheet carries first goes to the sheet-domain adapter, as
  ordinary modelling does: where it re-derives the joined body (flat
  material joined in a panel's plane, such as two flat sheets one
  `combine_any` copy joins at once), the body is a valid sheet and nothing
  is said. What it cannot re-derive stays an ordinary solid, its
  `sheet_state` invalid with the reason, and the feature warns in words:
  - a scaled copy (a Scale Pattern, a pattern's or mirror's `scale`):
    `the scaled copies of sheet F3.b0 are not sheet metal bodies: scaling
    changes the sheet's thickness`; joined to the sheet, `F3.b0 is no
    longer a sheet metal body: it is joined to a scaled copy of it
    (scaling changes the sheet's thickness)`;
  - a `combine_any` copy that touches several bodies at once: `F6.b0,
    F8.b0 are no longer sheet metal bodies: a copy of F6.b0 joins several
    bodies at once (a copy of a sheet is joined to one sheet at a time)`;
    one only partly touching one (`only part of a copy of … touches it`);
    a copy that is not a sheet joined to a sheet (`… which is not a sheet
    metal body`).

### Feature definitions > Sheet corners away from bends

An ordinary `fillet` of constant radii, or `chamfer` of equal distances,
on a valid sheet whose edges are all thickness edges at panel corners
(`sheet_reference` names each as a `corner`, with `straight: true`) rounds
or bevels them in the developed outline as
[sheet_corner_round](#sheet_corner_round) and `sheet_corner_chamfer` do:
beside a bend with a warning (`Fillet1 rounds a corner beside a bend:
rounded through the thickness in the sheet's flat outline, as Corner
Round does`, `bevels … as Corner Chamfer does`; the sheet-metal
reference's sheet rules), and away from every bend, when each corner lies between two straight
boundaries of its panel that no seam or bend tangent line joins, without
one: for example the inside corners at the back of a flange's rectangular
relief. The body stays a sheet: `sheet_state` is `valid`, `sheet_unfold`,
`sheet_refold`, `sheet_bend`, `sheet_fold`, `sheet_perforate`,
`flat_pattern`, `export_flat_pattern_dxf`, the `bend_table`, a drawing's
Flat Pattern view and a nested cut sheet have the rounded or bevelled
corners. The result is the ordinary feature's own shape, so the feature
does not warn. A round or bevel larger than the corner's sides fails with
the limit in words (`Fillet1 cannot round a corner of the sheet through
its thickness: the round is larger than the sides of the corner allow;
make it smaller.`, `… cannot bevel … the chamfer is longer than …`).
Corners on a seam or a bend's tangent line (other than the corner beside a
bend), or on an arc, and selections with an edge of a face's surface take
the ordinary feature, re-derived by the sheet-domain adapter or kept as an
overlay.

## Sheet-metal bodies

A body's sheet `status` ([`sheet_state`](#sheet_state)) is `valid`, `invalid`
after an operation without a sheet adapter, or `blocked` when a failed
operation kept geometry but stops it being used as valid material. A sheet
feature on an invalid sheet (Unfold, a flange) fails naming the feature that
took the sheet meaning away and its reason in words, without internal ids,
and points to Sheet Cut; on a blocked sheet it names the failed feature. A
failed operation blocks only its intended sheet targets, whatever its type (a
Dogbone, a Finger Joint or a Move Face as a Fillet or a Hole), not the bodies
a Thicken thickens or the tools of a Combine's cut across components;
suppression, rollback and Undo remove that failure when it does not apply any
more. An automatic
participant set is a dependency even when empty. Assembly-scoped cuts track
target BodyUid ownership and exclusions. A design without sheet features
keeps ordinary solids. The sheet feature types are MCP model commands
(`add_feature`); the sheet queries are MCP read-only queries (each entry says
so).

#### Sheet-metal bodies > Extrude Joins on a sheet

**What a Join gives up to stay sheet metal.** An Extrude Join whose material
lies in a flat face's plane, through the thickness, with square sides, gives
up what a sheet cannot hold there before it is united with the face, and the
body stays sheet metal:

- *A wall it runs into rips it by the corner gap.* Where all of its material
  lies on one side of another wall's thickness, with no bend between that wall
  and the face, and touches that wall's surface over its material, the
  material is cut back square to its own face so that its front and back stay
  the corner gap short of that surface. The gap is the sheet's thickness,
  Corner Seam's default. The place is recorded as a corner gap of the sheet
  (`gaps` of [`sheet_state`](#sheet_state)), as Convert to Sheet Metal's rips
  and Corner Seam record theirs, so the Flat Pattern develops the face with
  the gap and a later flange on several edges treats the place as a corner.

### Feature definitions > sheet_corner_seam

- The corner gap is recorded in the sheet's state (`gaps` of `sheet_state`,
  as a rip of Convert to Sheet Metal), so a later flange on several edges
  mitres its walls across it and the Flat Pattern holds it.

### Feature definitions > sheet_punch

**The sheet's state.** The body stays a sheet: the punch is kept in the
sheet's state (`sheet_state`'s `overlays`, `{"type":"punch","feature":…,
"panel":{…},"side":"front","points":[…],"u_axis":[…],"v_axis":[…],
"shape":{"form":"louver",…},"flat":"formed","clearance":4,"thickness":1}`,
the points and axes in the panel's chart, `side` the surface the forms
stand out of) and pressed again wherever the panel lies, so Unfold, Refold,
a flange, a later cut or a rules edit keep it. A component's form is kept
as `"shape":{"form":"component","tool":"F5.b0","cutter":"F7.b0",
"min":[-6,-6],"max":[6,6]}`: the box it covers on the face in its frame
(the tool's box grown by the thickness, with the cutting body's), its
footprint for the checks (edges, bends, other forms, beads) and for the
Flat Pattern's `footprint`; and the punch's `outline`, where the tool meets
the face (a section 0.0001 mm above it) and where the cutting body crosses
the sheet's middle, as lines, arcs and circles in the form's frame (a curve
of another kind as lines along it). A `sheet_fold` whose line leaves all of
a punch's forms on its moving side gives the punch to the moving panel.

### Feature definitions > sheet_bead

The body stays a sheet: the bead is kept in the sheet's state
(`sheet_state`'s `overlays`, `{"type":"bead","feature":…,"panel":{…},
"side":"front","chains":[…],"section":{…}}`, the centre lines in the
panel's chart) and pressed again wherever the panel lies, so Unfold,
Refold, a flange or a rules edit keep it. A `sheet_fold` whose line leaves a
bead on its moving side gives the bead to the moving panel (`panel` becomes
the fold's), so it folds with it. The Flat Pattern keeps the blank flat and
lists the beads (`flat_pattern`'s `beads`: `feature`, `direction` `up` when
the bead stands out of the viewed side, `outline` and `centerlines` as
lines and arcs in flat coordinates); the DXF draws them on the layer
`BEAD`.

## Bills of Materials

**Kind** is a computed component property (`Computed / Kind`, read-only,
never stored; [Properties](parameters.md#properties)): the component's
form and origin, worked out from its own bodies at the timeline marker.
Each body takes the first of these that holds:

| Kind | When |
|---|---|
| `Sheet part` | the body has a valid sheet state that belongs to its current shape (as the `sheet_state` query checks it); `Sheet metal` reads as it |
| `Build profile` | the component is a BUILD part that is a profile or cut to length |
| `Library part` | the component is a library part or a BUILD part |
| `Imported` | the body has no history: a base feature from an imported file (not the bodies of a design linked as a component) |
| `Solid` | any other body |

### Panelize > Panelize's Sheet Parts

- **Each panel's sheet.** The panel is rebuilt as a one-panel sheet of
  those rules from its face, as Convert to Sheet Metal does without bends:
  the face's outline read exactly from the body the step cut it from, the
  material behind it; the result is the panel's shape and its sheet state
  (`sheet_state`: one chart, no bends), its chart the Panelize's panel
  `<feature>` slot `<i>` (the i-th face). The flat pattern's x axis runs
  along the outline's longest straight edge, so its box (the list's
  `width` × `height`) is the panel's length and width along its own edges,
  not the design's axes. Names (Left, Right, …) come from the chart's
  outward normal. Code: `core/model/src/features/panelize.rs`,
  `core/model/src/sheet/folded/convert.rs` (`panel_plate`).
