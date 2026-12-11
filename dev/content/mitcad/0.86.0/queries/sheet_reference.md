{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sheet_reference",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/sheet_reference.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/sheet_reference.json)

Sheet-metal command UI and Flat Pattern DXF \> Picks as semantic references

## Native reference text

### Picks as semantic references

```json
{"query":"sheet_reference","body":"F3.b0","face":"F3:sheet_side0(F2:sheet_curve(c2[c1,c3]))"}
{"query":"sheet_reference","body":"F3.b0","edge":"E{F3:sheet_front(0)|F3:sheet_side0(F2:sheet_curve(c2[c1,c3]))}","at":[5,10,0]}
{"query":"sheet_seam","body":"F3.b0","stationary":{"feature":"F3","slot":0},"moving":{"feature":"F3","slot":1}}
```

`sheet_reference` names what a face or edge of a sheet body picked in the view
stands for. Sheet faces are named by their domains: `sheet_front(<slot>)` and
`sheet_back` for a panel, `sheet_bend_front`/`sheet_bend_back` for a bend, and
`sheet_side<slot>(<curve>)` (`sheet_bend_side` on a bend) for the wall along a
boundary curve, whose key is `<S>:sheet_curve(<segment>)` for a sketch curve or
`<G>:sheet_curve(<slot>)` for a generated one. The answer has `body` and
`domain` (`{kind, id}`); a wall, or the edge between a wall and its own
panel's surface, adds `boundary` (the Flange/Bend form `{panel, curve,
piece?}`), `pieces` (how many pieces of the curve the panel has) and
`straight`; the edge between two walls of one panel adds `corner` (the
Corner Round/Chamfer form, incoming and outgoing in the contour's direction,
with pieces when the curves have several) and `straight`. When a curve has
several pieces, `at` (a point of the pick in the body's coordinates) chooses
the nearest (and the answer's `boundary` carries the chart point `at` where
the piece number alone leaves several, mitcad#3726; an edit sends the stored
`boundary` with the query to keep its piece); without it `piece` is left out and the feature reports the
ambiguity. The kernel joins the coplanar caps of panels that meet at a seam
into one face named after one of them: on a panel's surface, an `at` outside
the named panel's material that lies on another panel's surface picks that
panel. A face of another kind, a domain the sheet does not have or a body
that is no sheet at the marker fail. `sheet_seam` gives the two boundaries of
the registered seam two panels share (a coplanar seam a Bend can fold),
stationary first; none or several fail.


## Extend and Joins that stay sheet

- `boundary` names the edge as a flange's does (the `sheet_reference`
  answer of a picked wall or edge: `panel`, `curve`, and `piece` where the
  curve has several); `distance` is a value above zero (an expression or a
  parameter, editable).

## Contour Flange on an edge

- `boundary` is the edge the section starts on (the Flange form, from the
  `sheet_reference` query of a picked edge or side face), and must be
  straight and free.

- `extent`, the part of the edge the section runs along (none: the whole
  edge). Distances along the edge are measured in its own direction, as a
  flange's offsets are (the `sheet_reference` answer's `axial` start and
  end):
  - `{"type":"offsets","start":s,"end":e}`: all but `s` at the edge's start
    and `e` at its end (Offsets from the Ends);
  - `{"type":"width","width":w,"from":ref,"reverse":false}`: `w` from a
    point: where `from` (a point: a vertex, a sketch or construction point;
    or a plane crossing the edge: a planar face, a construction or origin
    plane) meets the edge, else where the section's plane crosses it,
    towards the edge's farther end from there (the nearer with `reverse`);
  - `{"type":"between","from":ref,"to":ref}`: between two such points or
    planes, a point taken at its foot on the edge's line.
  An end of the span inside the edge gets the rules' bend relief (or
  `relief`), as a flange's offset end does.

## Corner Seam and Rip

**Corner Seam** (`sheet_corner_seam`) joins two flat walls that meet, or
nearly meet, at a corner. `edges` names one straight boundary of each
wall (the form Flange's `boundary` takes, from `sheet_reference`): the
ends of the two walls that face each other, the first wall first. The
corner's line is where the planes of the walls' outside surfaces (each
wall's surface away from the other wall) meet.

## Fillet and Chamfer on sheet corners away from bends

An ordinary `fillet` of constant radii, or `chamfer` of equal distances,
on a valid sheet whose edges are all thickness edges at panel corners
(`sheet_reference` names each as a `corner`, with `straight: true`) and
none beside a bend now also rounds or bevels them in the developed outline
as `sheet_corner_round` and `sheet_corner_chamfer` do, when each corner
lies between two straight boundaries of its panel that no seam or bend
tangent line joins: for example the inside corners at the back of a
flange's rectangular relief. The body stays a sheet: `sheet_state` is
`valid`, `sheet_unfold`, `sheet_refold`, `sheet_bend`, `sheet_fold`,
`sheet_perforate`, `flat_pattern`, `export_flat_pattern_dxf`, the
`bend_table`, a drawing's Flat Pattern view and a nested cut sheet have
the rounded or bevelled corners. The result is the ordinary feature's own
shape, so the feature does not warn. A round or bevel larger than the
corner's sides fails with the limit in words (`Fillet1 cannot round a
corner of the sheet through its thickness: the round is larger than the
sides of the corner allow; make it smaller.`, `… cannot bevel … the
chamfer is longer than …`). Corners on a seam or a bend's tangent line,
or on an arc, and selections with an edge of a face's surface go on as
before: the ordinary feature, re-derived by the sheet-domain adapter or
kept as an overlay.

## Diagonal corners, corner rounds at an arc, sheet corners by where they run

**Sheet corners named by two panels' walls.** The `sheet_reference` of an
edge between the side walls of two different panels whose names give no
corner (a wall's side named after another panel whose side lies in one
plane with it, as the far corner of a channel's second flange) is found by
where the edge runs, as an edge named after an ordinary feature is
(mitcad#242): the panel corner whose thickness edge it is.

## Corner Seam over bends and Rip at a picked point

- `at`: a point picked on the edge itself: how far along the edge it
  lies, 0 at its start and 1 at its end as the face's outline runs, so it
  keeps its place on the edge when the edge changes length.
  `sheet_reference` on a wall picked with `at` answers it as `along`, and
  gives the straight boundary's ends in its own direction as `line`
  (`{"start": [x, y, z], "end": [x, y, z]}`, on the face's front surface).

## Pieces of one edge beside a partial flange

A flange or contour flange that covers only part of a straight edge
(offsets, a width) trims the panel there and leaves the edge as free
stretches on its sides. The trim returns each stretch as a line of its own
with the source's piece number and the range 0 to 1, so `piece` and
`range` name all of them alike. A boundary reference then carries `at`,
a point of the panel's chart (the panel's own 2D coordinates, those of its
sketch for a Face) on the stretch:

- **Picks.** `sheet_reference` writes `at` (the middle of the picked
  piece) only where the piece number alone leaves several; elsewhere its
  answer is as before, and references without `at` resolve as before.
  Without a point picked on a wall of several pieces, `straight` says
  whether they are all straight (it was false), so the Flange's own
  refusal reaches the panel. The query takes an optional `boundary` (a
  stored reference on the same wall): with no point picked, it chooses
  the piece (the answer's `boundary` is the stored one) or refuses a
  stored piece that is gone in the words above.

## Sheet rules and base Face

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

## Folded sheet features

Omitted offsets are zero. Start/end are nonnegative distances along the
canonical axial direction `e`, chosen with `e cross outward = material normal`.
They leave positive axial width. Instead of offsets a flange may take
`"width": {"type": "middle", "before": b, "after": a}` (mitcad#242): it
covers `b` from the boundary's midpoint towards the start of `e` and `a`
towards its end. Such a width may pass an end of the boundary: the bend
covers the boundary only, and the wall continues past it beside the bend,
cut back at its root by the relief depth so that the bend's side stays
free (the `sheet_reference` answer for a straight boundary gives its
`axial` start and end, where these are measured from). An optional
`"root"` in the width sets that cut-back instead; `0` starts the
overhangs at the bend's moving tangent line, beside the bend's side (the
`.ipt` flanges' overhangs, mitcad#242); it must not be negative. Endpoints inside
material receive reliefs
outside the selected axial interval, opening through the moving side to its
free boundary. Explicit `relief` overrides the complete `bend_relief` rule.
Width is the actual positive clearance. Depth is penetration behind the
stationary tangent and must be positive (mitcad#242; it was at least one
thickness before, a convention rules of half a thickness do not follow). Rectangular relief has
a flat termination; round relief has a semicircular end and its depth includes
that tip, so depth must also exceed half the width. A flange spanning the
whole edge does not need endpoint relief. A tear would slit the bend zone
through the thickness without removing material. The chart solid and flat
pattern do not currently support this construction. New bend relief
definitions use a rectangular or round slot. A saved bend `tear` keeps its
original rectangular slot, width, depth and curve references, with a
warning. It can be edited in place or changed to a supported shape.

### Sheet-metal command UI and Flat Pattern DXF > The edges of stored corners

`sheet_corner_edges` gives the thickness edge each corner of a
`sheet_corner_round` or `sheet_corner_chamfer` (the form `sheet_reference`
answers, pieces included) lies on in the body at the marker, in the
corners' order: `{"body": "F3.b0", "edges":
["E{F6:sheet_bend_side0(F6:sheet_curve(40))|F6:sheet_side0(F5:sheet_curve(c2[c1,c3]))}"]}`.
It is the body's edge between a wall along one of the corner's curves and
another wall, of the same panel for a corner between two walls or the
side of a bend for a corner beside a bend (mitcad#1765, whose tangent line
to the bend has no wall), that `sheet_reference` names as that corner
(the edge's middle choosing among pieces). A corner the body has no edge
for is `null`: one the feature's own round or bevel took away (asked
after it), or curves that no longer meet. Where the kernel lists no edge
between two walls of the body, a corner between two walls is the edge
named after the walls of its curves. A body that is no sheet at the marker
fails, as for `sheet_reference`. The command UI asks it when it edits a
Corner Round or Corner Chamfer, once the timeline is rolled back to the
feature, so the view highlights the corners where the feature finds them
([app/COMMANDS.md](../../../app/COMMANDS-2.md#sheet-metal)). It is an MCP
read-only query.

### Sheet-metal command UI and Flat Pattern DXF > DXF export

With `folds` (mitcad#2442), a pattern laid flat by triangulation also has
the lines its triangles fold along on `BEND_UP` and `BEND_DOWN`
([Approximate development by
triangulation](#approximate-development-by-triangulation-mitcad2442)).
All four (five) layers are declared even when empty. Coordinates are the
pattern's frame (the fixed panel's material axes on the viewed side; `back`
mirrors `x`), so the drawing stays put when the body is edited, and are
written in `units` (the design's length unit when left out, mitcad#1408;
`mm`, `cm`, `m`, `in`, `ft` and the other units `set_units` reads; `unit` is
its older name) with `$INSUNITS` and `$MEASUREMENT` set
([DXF units](commands.md#the-length-unit-of-dxf-exports-mitcad1408)).
`version` is `r2000` (default) or `r12`. The answer has `path`, `body`, `unit`
and `units` (both the unit written), `stationary`, `reference_side`, `entities`, `layers` (`name`, `entities`),
`bends` (`up`, `down`) and `bounds` (in the unit). `mitcad-cli export-flat`
runs it; MCP's `model_export` takes `format: "dxf"` with `flat_pattern` (the
body) instead of `sketch`. The `sheet_reference`, `sheet_seam` and
`sheet_bodies` queries are MCP read-only queries, and the sheet feature types
and `set_flat_pattern`/`remove_flat_pattern` are MCP model commands.

## Mirrors and patterns of sheet metal bodies

A `mirror` or a pattern of bodies (`objects: {type: bodies}`) whose body is
a valid sheet metal body keeps the copies sheets (`core/model/src/sheet/body_copy.rs`,
`docs/sheet-metal.md`, "Implementation notes (mitcad#1450)"):

- **As a new body** (`F<pattern>.b<k>`): the copy takes the source's sheet
  state carried by the element's transform, its charts, bends, ports and
  straight-cut overlays moved with the material (a mirror turns each
  planar chart's material side with its plane). Its domains keep their
  identities (a sheet's domains are named per body), so later sheet
  features on the copy name the same panels as on the original, with the
  copy's body: `{"type":"sheet_fold","body":"F6.b0","panel":{"feature":"F3","slot":0},...}`.
  The copy's faces keep the copy's names (`F6:inst1(F3:sheet_back(0))`);
  `sheet_reference` reads the domain inside them. Fold, Flange, Cut,
  Unfold and the Flat Pattern work on it.
