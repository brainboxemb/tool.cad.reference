{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "sheet_reference",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/sheet_reference.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/sheet_reference.json)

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
the nearest; without it `piece` is left out and the feature reports the
ambiguity. The kernel joins the coplanar caps of panels that meet at a seam
into one face named after one of them: on a panel's surface, an `at` outside
the named panel's material that lies on another panel's surface picks that
panel. A face of another kind, a domain the sheet does not have or a body
that is no sheet at the marker fail. `sheet_seam` gives the two boundaries of
the registered seam two panels share (a coplanar seam a Bend can fold),
stationary first; none or several fail.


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
and centre of mass; the body then stays a valid sheet. Otherwise (material
added, a bend changed, walls not normal to the material, faces on the surfaces
broken by a dressup) the sheet is invalidated with that reason (`ordinary
modelling replaced this body and the sheet-domain adapter could not re-derive
its material: …`). An ordinary fillet or chamfer the domains cannot hold (a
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
([app/COMMANDS.md](../../../app/COMMANDS.md#sheet-metal)). It is an MCP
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
