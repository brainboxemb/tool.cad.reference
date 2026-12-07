{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "sheet_rules",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/sheet_rules.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/sheet_rules.json)

Sheet rules and base Face

## Native reference text

## Sheet rules and base Face

`sheet_rules` owns fabrication parameters. A `sheet_face` refers to an earlier
rules feature and closed regions of one sketch in its owning component. Rule
features may be shared across components. Rules use ordinary numeric or named
parameter inputs; `allowance.k` is dimensionless, all other rule values below
are lengths. Editing a shared rule changes all of its consumers.

```json
{"cmd":"add_feature","def":{"type":"sheet_rules","thickness":1,
 "bend_radius":2,"allowance":{"type":"k_factor","k":0.4},
 "reference_side":"front","bend_relief":{"type":"round","width":1,"depth":3},
 "corner_relief":{"type":"rectangular","width":1,"depth":3}}}
```

```json
{"cmd":"add_feature","def":{"type":"sheet_face","rules":"F2",
 "profiles":[{"sketch":"F1","region":"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}]}}
```

Lengths must be finite and exceed the modelling tolerance, `1e-7 mm`; K must be
finite in `[0,1]`. `bend_relief` takes `rectangular` or `round` and is used
where a flange, bend or fold ends inside the sheet. `corner_relief` also
takes `tear`. It supplies the Corner Relief feature when that has no
override, and a Flange cuts it by itself where its bend meets another bend at
a corner ([Corner relief at flange corners](#corner-relief-at-flange-corners-mitcad2342)).
The walls of a flange on several edges still meet by their miters and corner
gaps. Corner relief uses width for rectangular and round shapes. Its `depth`
field is retained for saved definitions. The optional
`flange_corner_relief` (true or false) turns the corner relief at flange
corners on or off. Rules saved without it, in designs made before
mitcad#2342, keep their flange corners as they were. `add_feature` and
`edit_feature` of `sheet_rules` set it to true unless the definition gives
`false`, so rules keep their old corners until they are edited. Base Face
does not create a bend or relief.
With `front`, material runs from sketch offset 0 to `+thickness`;
with `back`, it runs from `-thickness` to 0 along the sketch normal. Face creates
new bodies; it does not join existing solids.

Face retains exact line, arc, ellipse and spline boundaries, holes and separate
islands. Adjacent selected regions form one solid while keeping their semantic
panel identities, also after later folded features, whatever curve they meet
along (an arc or a spline as well as a line; mitcad#242). Initial panel slots follow canonical profile-key order.
Settled `panel_slots` in saved definitions retain removed references as
tombstones, so editing selection order does not reassign a panel. An edit
may rename a reference and keep its panel (mitcad#2285): a `panel_slots`
entry given in the edited definition with the number of a settled slot and
a profile of that definition takes the slot's place (its body index, face
names and what names them stay); other given entries are ignored, no slot
is made up and every settled slot stays. A definition given without
`panel_slots`, or with them as they were, keeps them as settled. A solid's
body index is its smallest contributing panel slot. Semantic face names include
`F3:sheet_front(0)` and `F3:sheet_back(0)`; source curve aliases remain on walls.

A changed profile is followed as Extrude follows its profiles (mitcad#1444,
see `SketchOutput::found`): a region key is built from the curves around the
region, so an edit of the outline (a corner rounded, a curve replaced, moved
or added) gives the same region a new key. Each profile reference then finds
the region inside the outline its stored key traces on the changed curves,
else the region with the most curves in common, and the Face warns
`region r{…} found as r{…} after a change in Sketch1` (the notice points at
the region). The region found keeps the reference's panel slot, so the
panel's identity, its face names and the later folds, flanges and other
sheet features that name it keep working; the walls are named by the
region's current curve segments, so a wall along an unchanged curve keeps
its name. A reference that finds no region (its curves deleted) fails with
`Sketch1 has no profile r{…}`. Curves are known by their ids, which continue
from the highest one in use: a curve drawn into a sketch emptied of its
curves and points takes the id `c1` again, and a reference with a `c1` then finds that
curve's region, as an extrusion's profile does. A reference whose region the edit split into
pieces fails with `region r{…} is split into r{…} + r{…} after a change in
Sketch1; select the profiles again`, unless each piece other than the main
one (the one with the most curves in common) is selected by a reference of
its own: then the main piece keeps the reference's slot and each other piece
the slot settled for its own reference. The pieces get no slots made up at
evaluation: panel slots are settled in the definition when the Face is
edited, and a slot given at evaluation could be handed to another region by
a later edit, renaming panels and bodies without notice. So the Face fails
until the pieces are selected, and selecting the other pieces (the stored
reference still selects the main piece) keeps the existing panel's slot and
names. Two references that find the same region (an old key and the current
one) make one panel, under the reference that names it by its own key. A
joined Face (`body` below) finds its profiles in the same way, but adds every
piece of a split region (with the warning naming them), since its material
has no panel identity of its own.

A Face with `"body": "F3.b0"` is joined to that sheet in a panel's plane
(mitcad#242): its sketch lies on the front or back surface of a planar panel
of the body, it uses the body's rules, and its regions are added to that
panel's material through the thickness (one union, so the regions must
touch or overlap the panel; touching several coplanar panels is refused).
The added material has no panel identity of its own: its sketch curves are
the panel's boundaries (lineage), as a coplanar join leaves no seam. A face
in no panel's plane joins by a bend with `bend_edges`, and a Face's
material may lie on either side of its sketch plane or both
(`thickness_side`): [Face options: thickness side and Bend
Edges](commands.md#face-options-thickness-side-and-bend-edges-mitcad3128).

```json
{"cmd":"add_feature","def":{"type":"sheet_face","rules":"F2","body":"F3.b0",
 "profiles":[{"sketch":"F4","region":"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}]}}
```

```json
{"query":"sheet_state","body":"F3.b0"}
```

The body query returns `body`, `owner`, `status`, hex `version` and
`shape_generation`, `rules`, `rules_version`, exact `panels`, `invalidated`,
`blockers` and textual `diagnostics`. Each panel has `id:{feature,slot}`, a
component-local sketch `frame`, and `region.loops`, each with named exact curve
segments. Omitting `body` returns an array of current sheet entries. A missing
or unavailable body returns `{body,status:"unavailable"}`. `status` is `valid`,
`invalid` after an operation without a sheet adapter, or `blocked` when a
failed operation retained geometry but prevents using it as valid material.
Invalidity takes precedence when both causes exist; `blockers` still reports
every responsible failed feature. `invalidated` names the first operation that
took the sheet meaning away; later operations on the invalid body do not
replace it.

`{"query":"sheet_rules","feature":"F2"}` returns
`{feature,status,version,rules}` with resolved numeric rules. An unavailable
rule returns `{feature,status:"unavailable"}`. Omitting `feature` returns all
available rule outputs. Both queries are available through MCP's read-only
query interface. Feature previews additionally report `sheet_states` from the
preview result; querying the committed document does not publish the preview.

Shape and sheet domains are one evaluated result, including cache restoration.
Ordinary Booleans, scales and face operations invalidate affected sheet meaning;
they retain the solid. An ordinary feature (or a base feature) that replaces a
valid sheet's body goes through the sheet-domain adapter first (mitcad#242):
where its result is still the sheet's material changed through the thickness of
planar charts (a cut, a hole, a mirror or pattern of them, a rounded or bevelled
contour corner), each planar chart's new outline is read from the result's
faces on its front surface, the material it lost is removed from the domains as
`sheet_cut` removes regions (new curves are generated curves of the feature,
`F<feature>/g<k>`), and the rebuilt sheet must have the result's volume, area
and centre of mass; the body then stays a valid sheet. Material it added in
a panel's plane, through the thickness with walls normal to it and touching
the panel's material (an Extrude Join of a sketch on the sheet's face by its
thickness into it) is united with that panel, and its edges on the Extrude's
profile curves keep those sketch curves' identities (mitcad#3117, [Extend and
Joins that stay sheet](commands.md#extend-and-joins-that-stay-sheet-mitcad3117)).
Otherwise (material added outside a panel's plane or thickness or touching no
panel, a bend changed, walls not normal to the material, faces on the
surfaces broken by a dressup) the sheet is invalidated with that reason
(`ordinary modelling replaced this body and the sheet-domain adapter could
not re-derive its material: …`). An ordinary fillet or chamfer the domains cannot hold (a
countersink at a hole's edge, a rounded surface edge) is instead kept as a
`change` overlay of the sheet (`sheet_state.overlays`: `{"feature", "type":
"change", "placement", "removed"}`): every later sheet feature rebuilds the
solid from the domains and makes the material it changed again (its body
before it against its result, moved with the body), and the developed form
(Unfold, Refold, Fold, Bend, Flat Pattern) is refused, as for straight cuts.
`sheet_reference` names an edge such an ordinary feature named (a thickness
edge at a panel corner) by where it runs: the corner whose vertex it joins on
the front and back surfaces. A straight edge such a feature named on a
panel's front or back surface (the outline of material a Join added to a
panel in its plane, mitcad#2117) is the boundary it runs along: the answer
of a picked wall (`boundary`, `pieces`, `straight`, `axial`) with its
`domain` and the `surface` it lies on (`front`, `back`), when exactly one
straight boundary piece of the panels' charts holds both its ends; a planar
face such a feature named, with `at`, is the panel whose surface holds that
point on its material (`domain`).

An ordinary Fillet of constant radii, or Chamfer of equal distances, whose
edges are all thickness edges at panel corners of a valid sheet, one at
least beside a bend (a wall's side meeting its bend, mitcad#1765), rounds or
bevels them as `sheet_corner_round` and `sheet_corner_chamfer` do in the
developed outline, so the body stays a sheet whose Flat Pattern has them;
the feature warns `Fillet1 rounds a corner beside a bend: rounded through
the thickness in the sheet's flat outline, as Corner Round does` (`bevels
… as Corner Chamfer does`), and a corner it cannot trim there fails with
the reason in words. `sheet_reference` on the edge between a panel's wall
and a bend's side (`E{F6:sheet_bend_side0(…)|F6:sheet_side0(…)}`) answers
the panel's corner between that wall and its tangent line to the bend.
Corners away from every bend go the same way without the warning
(mitcad#3456, [Fillet and Chamfer on sheet corners away from
bends](commands.md#fillet-and-chamfer-on-sheet-corners-away-from-bends-mitcad3456)).

An ordinary feature that only removes material across one or more folded
bends (an extrusion cut through both flanges at a bend, a hole reaching a
bend; mitcad#1628) is applied as `sheet_cut` applies its profiles: every
chart's footprint is read from the result's faces on its front surface (a
panel's plane, a bend's cylinder, whose faces' own parameter curves map
exactly into the bend's developed coordinates), the material each chart lost
there is mapped into the developed plane of a panel with the touched bends
opened, removed from every chart in that plane in one trim whose seams are
the registered ports, and the bends are folded again. The sheet stays valid:
Unfold, Refold and Flat Pattern work, and the flat pattern shows the cut's
developed outline. In a bend the cut then runs through the thickness normal
to the material, not along the feature's walls: where the rebuilt sheet
differs from the feature's result (only inside the bends it crosses, and
only where the feature cut through the material there), the body becomes the
rebuilt sheet and the feature has a warning (`Extrude2 cuts across a bend:
cut normal to the sheet there, as Sheet Cut does`). Material added across a
bend, a cut in a bend that does not go through the material, or walls in a
panel that are not normal to it invalidate the sheet with that reason as
before. A sheet feature on an invalid sheet (Unfold, a flange) fails
naming the feature that took the sheet meaning away and its reason in
words, without internal ids, and points to Sheet Cut; on a blocked sheet it
names the failed feature.

A pattern or mirror of features may repeat sheet features (a joined
`sheet_face`, `sheet_flange`, `sheet_cut`, corner rounds, chamfers and reliefs)
together with ordinary ones on one valid sheet body (mitcad#242). The copies are
made one after another in timeline order and keep the body a sheet: a flange
is built again on the copy of its boundary (the panel boundary of the current
sheet that the element's transform carries the original's boundary onto), its
bend turning to the side the transform carries the original's side to, its
offsets and width turned with the boundary; every other feature repeats the
material it changed (what it added joined, what it removed cut, both moved by
the transform), after which the sheet's domains are re-derived as above. A
straight `sheet_cut` is cut again from the copy of its sketch's plane along
the copy of its direction (re-derived, or an overlay where it crosses a bend),
and the copy of a feature the sheet keeps as a `change` overlay (an ordinary
fillet or chamfer, also on its own in the pattern) is kept as one too, the
original's change moved by the transform. Each
copy's domains and curves carry the pattern's identity, numbered per copy
(slots offset by 100000 for each). Copies of features on several bodies, or on
a body that is not a valid sheet, are made as for ordinary features (the
material they changed, without re-deriving the sheet). A rigid Move or Align transforms the domains, and
Component from Bodies changes their owner atomically. Occurrence placements do
not change component-local domains. Generic body copies and split pieces without
a sheet adapter report invalid sheet semantics. A failed operation blocks only
its intended sheet targets; suppression, rollback and Undo remove that failure
when it no longer applies. An automatic participant set is a dependency even
when empty. Assembly-scoped cuts track target BodyUid ownership and exclusions.

Paste New copies the sheet rules and their parameter-expression dependency
closure, including rules outside the component subtree. The copied rules are
independent by default and precede their consumers. Feature, sketch, body and
panel provenance references are remapped. Save/reopen recomputes definitions or
restores matching geometry and sheet deltas together; old designs without sheet
features retain ordinary-solid behaviour. Rules, Face and the folded operations
below are native model features. Production Unfold/Refold, Flat Pattern, sheet
Cut and DXF follow [the sheet-metal contract](../../../docs/sheet-metal.md).


### Import and export > .ipt import

`{"cmd": "import_ipt", "path": "part.ipt", …}` (C++ `Document::command`,
or `Document::import_ipt(path, json)` for the report alone) imports an
`.ipt` part file (mitcad#60; `core/ffi/src/ipt_import.rs`, the reader is
[core/ipt](../../ipt/README.md)):

- **With its history** (the default when the file's definitions segment
  has features or parameters; stages 2 and 3): the part's parameters with
  their expressions, its sketches, work planes and features, decoded into
  the import's dump IR (`mitcad_ipt::design`) and replayed by the same
  importer as the `.f3d` import ([.f3d import with the
  timeline](#f3d-import-with-the-timeline)): each feature is checked
  against the state of the ASM history stored in the B-rep record that its
  operation made, and comes in as the bodies of that state where it
  cannot be replayed (`fallback`); the final bodies are compared with the
  stored ones. The report adds `history` (true), `parameters` (the
  definitions segment's parameter records: `records`, `model`, `user`,
  `outside` (not the part's: annotations, reference dimensions, features'
  own tables), `internal` (`RDxVar<n>`), `unread`), `expressions`
  (`translated`, `agree`: evaluated to the stored value, `differ`,
  `not_translated`, `computed` (parameters whose value the model computes,
  not their expression: the stored value comes in), each `name: why`),
  `features` (items with a history
  state), `features_with_states` (of them, those whose state the history
  has), `counts` (items per outcome), `design` (the importer's report:
  `items`, `parameters`, `history`, `bodies`, `warnings`, as for
  `import_f3d`), `design_text` (its text), `replayed` (false when the
  hang watchdog gave up on the replay outside its items, so that the stored
  bodies came in without the timeline; mitcad#507) and `seconds` {`read`,
  `import`}; `imported` lists the document's bodies after the replay
  (`feature` is the feature that made the body, `feature_name` its name
  for a person, mitcad#1741). Sheet-metal faces,
  flanges on one edge and cuts through the sheet replay as `sheet_rules`
  (named `Sheet rules <style>`, before the first face), `sheet_face`,
  `sheet_flange` and `sheet_cut` (mitcad#211; the `.f3d` import's base and
  edge flanges likewise, its open and flat hems as `sheet_flange`s of 180
  degrees, mitcad#1364, its rolled hems as flanges past 180 degrees with no
  wall and its teardrop, rope and double hems as flanges with that `hem`
  form, mitcad#1378; `core/import/docs/f3d-sheet-metal.md`, *Sheet metal*).
  Sketches and work planes come in shown or hidden as the file's browser
  shows them (mitcad#2649; the light bulb is a flag of each record,
  `mitcad_ipt::design::SHOWN`): a light bulb is kept where it differs
  from MitCad's default (a used sketch shown, an unused one hidden, a
  work plane hidden), and the design's report counts them in its
  `light_bulbs` (`light bulbs: …` in its text). `hidden_by_file` counts
  items with a known, off light bulb that came in hidden.
  `hidden_by_default` counts items hidden with no light bulb read from
  the file. An `.iam` import's components copy the part's light bulbs.

## Lofted Flange

A sheet-metal transition made directly as sheet between two sketch
profiles (ducts, hoods, hoppers), with `add_feature` and `edit_feature`,
ordinary parameters, preview, Undo and persistence. Its rules are a
`sheet_rules` uid or the rules' definition inline, as a Face's. The
geometry and its conventions are in
[docs/sheet-metal.md](../../../docs/sheet-metal.md#lofted-flange-mitcad2512).

## Bend tables and unfold equations

Two more allowance methods of `sheet_rules` (and of a fold's own
`allowance` on `sheet_flange`, `sheet_bend` and `sheet_fold`), beside
those of [Sheet process profiles](commands-2.md#allowance-methods). Each gives a fold
its flat length `A` at the fold's own angle; the fold engine takes the
effective K-factor `(A / |angle| - r) / t` from it, as for every method,
so the Flat Pattern, its DXF, `export_bend_table` (its `k_factor` and
`allowance_mm` columns) and a drawing's flat pattern view follow the
chosen method. The `sheet_bodies` query names it in `allowance`
(`bend_table`, `equation`; `k_factor` is null), and the browser's rules
row says "bend table" or "unfold equation".

## Contour Roll

A rolled sheet made by turning an open profile about an axis (Sheet
Parts › Create › Contour Roll): a cylinder or cone segment, a ring with a
flared or flanged edge. A new sheet body `<feature>.b0` of the rules
`rules` (a `sheet_rules` feature, or its definition inline as for
`sheet_face`, made in the same undo step).

## Panelize's Sheet Parts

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
  step; the reply's `deleted` lists them (mitcad#3471,
  `DocState::panel_rules_going`). The Sheet Rules panel opened on them
  shows Process **From Material** (rules without a `process`), and OK
  without a change sends them back without one.

### Sheet-metal command UI and Flat Pattern DXF > A Face with rules of its own

In `add_feature` and its `preview`, a `sheet_face` whose `rules` is a rules
definition (`type` `sheet_rules` may be left out) adds a `sheet_rules`
feature just before the Face and the Face using it: one undo step named after
the Face (`Add SheetFace1`), one recompute, the Face's `uid` and `name` and
the new `rules` uid in the answer. The preview evaluates both on a copy and
reports the Face. A saved Face always refers to its rules by uid; `edit_feature`
takes no inline rules (editing the rules is editing their feature, which every
Face using them follows).

## Contour Flange, Convert to Sheet Metal and Perforate

Three sheet features of mitcad#461, with `add_feature` and `edit_feature`,
ordinary parameters, preview, Undo and persistence. Contour Flange and
Convert to Sheet Metal take their rules as a Face does: a `sheet_rules`
uid, or the rules' definition inline (a `sheet_rules` feature is added just
before them in the same undo step). The geometry and its conventions are in
[docs/sheet-metal.md](../../../docs/sheet-metal.md#implementation-notes-mitcad461).
