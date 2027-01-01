{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sheet_state",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/sheet_state.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/sheet_state.json)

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
`notices`, and when present `opened_panels`, `overlays`, `gaps`,
`cut_walls`, `copiers` and `approximation`. Omitting `body` returns an array of every current sheet entry.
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
- `cut_walls`: the walls ordinary features cut into the flat panels and, square
  to the sheet, across its bends, each `{"domain", "curve", "face"}`: the panel
  or bend, the curve the cut gave it and the wall by the cut's own name
  (`"F5:side(c1)"`; a wall through a bend has an entry in each panel and bend). References find a wall by them
  under its other name ([Names after a sketch
  change](core.md#names-after-a-sketch-change)). A wall
  of a sheet's copy (a mirror's or a pattern's) has `"copy"` too, its name
  as the copier named it (`"F6:inst1(F5:side(c1))"`): on the copy, and in a
  sheet the copy was joined into, that name finds it, and the name in `face`
  means it on the copy alone. A wall that a Combine brought from another sheet
  has `"of"`, the body it was on. A state
  saved by an older version has none until it is recomputed.
- `copiers`: on a copy of a sheet, the mirrors and patterns it was copied by,
  each `[feature, role]` (`["F6", "inst1"]`), the last one first. The copy has
  the copier's names (`F6:inst1(F3:sheet_back(0))`) until a sheet feature
  builds it again, then the sheet's (`F3:sheet_back(0)`); references find its
  faces, walls and rims by either.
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


### Identities and names > Names after a sketch change

A hole that an ordinary feature (an Extrude cut, a Combine) cut into a sheet
has two names: the cut's own wall, `F5:side(c1)`, and, once a later sheet
feature built the sheet again, the sheet's, `F3:sheet_side0(F5:sheet_curve(0))`.
Before rule 2 a face name by either finds the wall by the other, as the sheet
records them (`cut_walls` of
[`sheet_state`](sheet-metal.md#sheet_state)), also for an edge or a vertex of
it and in a key; the feature does not warn, as nobody changed the hole. So a
projection, a joint origin or a fillet on the hole holds when a Sheet Cut is
put before it, suppressed or deleted. On a mirrored or patterned copy of the
sheet the two names are the copy's, `F6:inst1(F5:side(c1))`, and the sheet's;
where a join makes one sheet of the two, the copy's name finds the copy's wall
only, never the original's. A hole that is gone stays gone, and a
name that several walls of the sheet carry fails with the candidates (`a
reference is ambiguous after the sheet was built again: it could be any of 2
walls`). The same holds for a cut across a bend, in the bend and in the panels
beside it, where its wall is square to the sheet. Such a wall is one face as the
cut leaves it, and one in each panel and bend it runs through once the sheet is
built again: an edge or a vertex of it finds the one that meets its other faces,
the whole wall as a face is then any of several walls (the error above), and a
face reference to one of them finds the cut's whole wall when the sheet feature
goes, with the warning `… after an earlier change joined its pieces`. A wall
that leans in the bend, which `sheet_walls` `square` makes square there, is
another wall and has no record: rule 5 (`core/model/src/features/cut_walls.rs`,
`core/model/src/sheet/rederive_bend_walls.rs`).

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

## Saving a component as a design

- **References outside it.** What the component's features (and those of
  the components inside it) refer to outside it cannot be carried. Each
  reference is frozen at its current geometry in the new design, the way
  a broken link keeps what it last had; this design does not change:
  - a sketch on another component's face or plane lies on that plane,
    fixed: the XY plane with the sketch's frame (`frame`) where the plane
    is now. An origin at the face's center (`origin`) is in that frame and
    is not kept on its own, so the sketch stays in its place;
  - a projection of another component's geometry keeps its curves where
    their sources are now, unlinked, as fixed references (as Clean Up
    Stale Projections unlinks one);
  - a 3D sketch keeps its plane and its kept projections as a planar
    sketch does; its points attached outside are fixed where they are, and
    a reference curve of geometry outside follows a kept curve (a detached
    Reference Edges right before the sketch) that runs where the sketch
    had it. A curve that cannot be kept so (a helix) is listed as left
    out;
  - a Reference Faces or Reference Edges keeps the shape it has, as
    `Detach from Source` does, and forgets its sources outside;
  - a sketch outside the component whose profiles a feature of it takes
    is copied in as a sketch of the feature's component
    ([Sketch profiles of other
    components](sketch-projections.md#profile-links-through-copies-moves-saves-and-replacements));
  - a construction plane, axis or point on other components' geometry
    (`links`, `datum_links`, `origin_links`) becomes a `fixed` one where it
    is now;
  - bodies of other components a feature reads (a combine's tools, an
    extrusion's or revolution's objects, a sweep's path and guide
    surfaces, a split's tools, a derive's bodies, a pulley's, gear's or
    bearing's shaft, a weld's parts, the faces a 3D sketch's points lie on
    and its relations take) become hidden copies of those bodies as they are
    before the feature, in a base feature of the feature's component
    just before it; the feature reads the copies, and the references to
    their faces, edges and vertices (in it and in the features after it)
    name the copies' faces (`<base>:import(<k>)`). A later feature that
    reads the same body as it was (the same link, the same feature's
    result) reads the same copy; one that reads it after another
    component's feature changed it gets a copy of its own. A body transfer
    from outside becomes such a base feature of the bodies it moved in,
    shown, and the transfer goes;
  - the bodies a feature of another component made in it, or in a
    component inside it (a new-component operation, Create Components from
    Bodies), become a base feature of that component before the first
    feature after that one, as they are after it, and the later features'
    references to their faces follow. A frozen body keeps the side it has
    down on the print bed ([A body's print
    orientation](printing.md#a-bodys-print-orientation));
  - a move's points and axes (`from_occurrence`, `to_occurrence`,
    `point_occurrence`, `axis_occurrence`; Move, Move of occurrences, Move
    Face) and a point pattern's target and anchor points (`occurrence`)
    picked on another component become `fixed` points and axes in the
    feature's component's coordinates, without an occurrence: where the
    feature last found them (the points and axis its motion was worked out
    from, the pattern's anchor moved by each element's translation), or,
    for a move along an axis and a feature without a result, where the
    geometry and its occurrence are at the timeline marker. One that cannot
    be found at all stays as it is and is listed as left out (the feature
    then fails in the new design, as it does in this one);
  - a Coordinate System to Coordinate System frame (`frame_to_frame`)
    with a reference picked outside: with nothing of it inside (a
    `coordinate_system` picked outside, or a point and axes all outside, or
    a point outside with its axes left out) the frame is fixed whole where
    it is at the timeline marker: a fixed plane with its X, its flips
    folded in, its `offset` and `angle` kept. With a point and axes partly
    inside, only the references outside are fixed, in the feature's
    component's coordinates, without their occurrence paths: the `origin`
    as a fixed point (`{"point"}`) where it is now, a `z_axis` or `x_axis`
    as a fixed axis (`{"origin", "direction"}`) along the direction it
    gives the frame now (a straight edge pointing away from the frame's
    origin as it is now), before the flips. The references inside, the
    flips, the offset and the angle stay as they are, so the frame still
    turns and moves with the saved component's own geometry in the new
    design. Each reference outside is listed once, `kind` `point` for a
    coordinate system or an origin and `axis` for an axis, `frozen` true
    (false, and the reference left as it is, when it cannot be found at
    the timeline marker);
  - a Shaft Spline that mates the spline of a shaft in another component
    (`mate`, `mate_link`) takes the mate's `standard`, sizes (`module`,
    `teeth`, `reference_diameter`, `pressure_angle`, `root`, `size`) and
    `angle` as its own values, and its mate goes. The sizes are the values
    of the shaft's spline now; the angle is the one that puts the spaces on
    the shaft's teeth where the two are assembled, in the hub's
    coordinates. When the shaft's spline has no result (it is suppressed or
    fails) there is no angle to keep: the command is refused, naming the
    hub's spline and the shaft's occurrence. A hub's keyway that mates a
    shaft's (`shaft_groove`) takes its `standard`, `size`, `width` and
    `angle` alike;
  - an assembly cut's targets in other components (`cut_scope`) are left
    out;
  - joints, rigid groups, motion links and assembly constraints of other
    components that join an occurrence inside it stay in this design and
    are listed as left out;
  - a frozen body keeps the appearances and filament materials of its
    faces, also an appearance that follows a feature outside, by the
    copy's names of them. The attributes of the component's own bodies
    that name such a face (its appearance and filament material, the print
    bed face, the faces of the print appearance) follow those names, as
    the features' references do: the second piece of a Split of a frozen
    body keeps its painted faces and its side down. What was given to a
    face that a feature outside made and no frozen body has goes. The
    print appearance of a frozen body is on the same faces in the new
    design, also when the component's features changed the body, and a face
    that a feature outside made (a hole's) still counts as that kind. The
    wall of a cut in a sheet that a later sheet feature built again, also in
    a mirrored or patterned copy of it, keeps all this by either of its names
    ([`sheet_state`](sheet-metal.md#sheet_state)'s `cut_walls`), on the
    component's own bodies too: the second piece of a Split of such a sheet,
    and a copy of it made in the component.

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

## Print appearances

`setting`:

- **Threads in sheets.** A cosmetic thread on a hole of a sheet, or of a
  mirrored or patterned copy of it, counts on that hole's wall and on the
  copies made of that body after the thread, not on the same hole of the other,
  by whichever of the wall's names ([`sheet_state`](sheet-metal.md#sheet_state)'s
  `cut_walls`) it was put on and whether or not a later sheet feature built
  either again. So it does in the design a component is saved as.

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
