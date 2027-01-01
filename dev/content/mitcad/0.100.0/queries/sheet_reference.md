{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sheet_reference",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/sheet_reference.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/sheet_reference.json)

Queries \> sheet\_reference

## Native reference text

### sheet_reference

```json
{"query": "sheet_reference","body":"F3.b0","face":"F3:sheet_side0(F2:sheet_curve(c2[c1,c3]))"}
{"query": "sheet_reference","body":"F3.b0","edge":"E{F3:sheet_front(0)|F3:sheet_side0(F2:sheet_curve(c2[c1,c3]))}","at":[5,10,0]}
```

What a face or edge of a sheet body picked in the view stands for, in the form
the sheet features store (faces named by their domains: [Sheet-metal
bodies](#sheet-metal-bodies); the boundary form: [Boundary
references](#boundary-references)). Arguments: `body`, `face` or `edge`,
optional `at` (a point of the pick in the body's coordinates) and optional
`boundary` (a stored reference on the same wall, which an edit loads). On a
contour roll `blank_at` (`[x, y]`, a point of its blank) instead of `face` and
`edge` asks where that point lies on the body.

- On a sheet a feature took away (`invalid`), a pick that cannot be answered
  is refused with that feature and why (`this body is no longer sheet metal:
  Extrude1 changed it …`), not as a wall that is not its own; so are
  `sheet_seam` and `sheet_flange_corners`.
- The answer has `body` and `domain` (`{kind, id}`). Only the walls along a
  contour roll with a section of arcs alone have no `domain`: they answer
  `wall` and the arc the roll runs along as `bend` ([picking an
  arc](#unfold-of-a-contour-rolls-chosen-arcs)).
- A front or back face of a lofted flange on one of its folds (picked with
  `at` within the bend's lines, or beside a sharp fold), or of a contour
  roll on an arc of its profile, adds `fold` (`{feature, slot}`): the bend
  as the Flat Pattern numbers it, which a Sheet Cut's `open_bends` takes.
  That name as a bend's face (`F5:sheet_bend_front(0)`)
  answers the lofted flange's or the roll's panel with the same `fold`, and
  where the bend lies on the body (an edit loads a Sheet Cut's Across Bends
  so): a roll's arc as `face`, the front face of the piece of
  the roll's section it turns (`<F>:side(c<k>)`), a lofted flange's fold as
  `at`, a point of its front on the fold's line where the blank has material
  (its middle first, then points nearer its ends). That face, or a front face
  picked at that point, answers the same `fold`.
- A wall, or the edge between a wall and its own panel's surface, adds
  `boundary` (the Flange/Bend form `{panel, curve, piece?}`), `pieces` (how
  many pieces of the curve the panel has) and `straight`. For a straight
  boundary the answer gives its `axial` start and end, from which a flange's
  `width` (`middle`, `before`, `after`) is measured.
- A wall picked with `at` (a point picked on a straight edge) also answers how
  far along the edge it lies as `along` (0 at its start, 1 at its end as the
  face's outline runs), and gives the straight boundary's ends in its own
  direction as `line` (`{"start": [x, y, z], "end": [x, y, z]}`, on the face's
  front surface). A Rip's `single_point` `at` takes `along`
  ([`sheet_rip`](#sheet_rip)).
- The edge between two walls of one panel adds `corner` (the Corner
  Round/Chamfer form, incoming and outgoing in the contour's direction, with
  pieces when the curves have several) and `straight`.
- The edge between a panel's wall and a bend's side
  (`E{F6:sheet_bend_side0(…)|F6:sheet_side0(…)}`) answers the panel's corner
  between that wall and its tangent line to the bend.
- The edge between the side walls of two different panels whose names give no
  corner (a wall's side named after another panel whose side lies in one plane
  with it, as the far corner of a channel's second flange) is found by where
  the edge runs, as an edge named after an ordinary feature is: the panel
  corner whose thickness edge it is.
- **An edge in several pieces.** When a curve has several pieces, `at` chooses
  the nearest, and the answer's `boundary` carries `at` (the middle of the
  picked piece, a point of the panel's chart) only where the piece number
  alone leaves several pieces (a flange's edge in several pieces:
  [`sheet_flange`](#sheet_flange)). With no point picked, a given `boundary`
  chooses the piece (the answer's `boundary` is the stored one) or the query
  refuses a stored piece that is gone (`the selected piece of the sheet's edge
  is no longer there: select the edge again`); without either, `piece` is left
  out, `straight` says whether the pieces are all straight (so the Flange's
  own refusal reaches the panel), and the feature reports the ambiguity.
- **Joined caps.** The kernel joins the coplanar caps of panels that meet at a
  seam into one face named after one of them (on a flat sheet of several
  panels in one plane the whole front is one face). On a panel's surface, an
  `at` outside the named panel's material that lies on another panel's surface
  picks that panel. The edge between a panel's wall and such a face answers
  the wall's boundary, as for the edge between the wall and its own panel's
  surface (the panel named by the cap and the wall's panel lie in one plane),
  `straight` for a straight one.
- An edge an ordinary feature named (a thickness edge at a panel corner) is
  named by where it runs: the corner whose vertex it joins on the front and
  back surfaces. A straight edge such a feature named on a panel's front or
  back surface (the outline of material a Join added to a panel in its plane)
  is the boundary it runs along: the answer of a picked wall (`boundary`,
  `pieces`, `straight`, `axial`) with its `domain` and the `surface` it lies on
  (`front`, `back`), when exactly one straight boundary piece of the panels'
  charts holds both its ends. A planar face such a feature named, with `at`, is
  the panel whose surface holds that point on its material (`domain`).
- **Walls an ordinary feature named** (what an Extrude, a Hole or
  a Combine cut, or the sides of what an Extrude joined, `F5:side(c1)` until a
  sheet feature builds the body again) answer as a wall with the sheet's own
  name, straight or curved: the side face, and its edges on the panel's front
  and back. They add `flat_face: true`, which says the pick is a wall of a
  flat face. A wall is told by where it runs, or where a rounding took its rim
  by the sheet's record of the cut's walls. A side face that runs on through a
  bend is the panel's or the bend's that `at` lies on; without `at` it answers
  `flat_face` alone. An edge where a bend or another panel joins on is no such
  wall.
- **One edge along several pieces.** Where the body has one edge or side face
  along several pieces of the panel's outline (a Join whose side goes on from
  the panel's in one line), `boundaries` lists them all in the outline's order,
  and `boundary` is the piece at the point picked. A
  [`sheet_flange`](#sheet_flange) on the whole edge takes one with `run`, or
  all of them.
- **A wall's name on the body.** With a stored `boundary` and the wall's name
  by the sheet, the answer adds `face`, the name the body at the marker has
  for that wall, where it is another (`F5:side(c1)` for
  `F3:sheet_side0(F5:sheet_curve(0))`).
- A [sheet_lofted_flange](#sheet_lofted_flange)'s front and back faces
  (`<F>:lofted_front(<i>)`, `<F>:lofted_back(<i>)`, one for each region of
  the transition) are its one panel, `{"kind": "panel", "id": {"feature":
  "<F>", "slot": 0}}`. A [sheet_contour_roll](#sheet_contour_roll)'s faces
  named after its section's front and back curves (`<F>:side(c<k>)`, `k`
  from 1 to the profile's pieces `m` and from `m + 2` to `2m + 1`) are the
  roll's panel; the lines across the section's ends and the roll's start and
  end are no surface and fail. So Sheet Cut's and
  [set_flat_pattern](#set_flat_pattern)'s `stationary` come from a pick of
  either body's face; the Flat Pattern keeps the chart's own layout.
- A face of another kind, a domain the sheet does not have, or a body that is
  no sheet at the marker fail.

It is an MCP read-only query. Code: `core/model/src/document/flat_patterns.rs`
(`sheet_reference_json`), `core/model/src/sheet/pick.rs` (`boundary`,
`picked_reference`, `reference_kept`, `coplanar_panels`,
`between_panel_walls`, `along`, `line`, `parse_face`, `rolled_face`,
`developed_fold`, `fold_on_body`), `core/model/src/sheet/pick_walls.rs` and
`core/model/src/document/sheet_walls.rs` (walls an ordinary feature named).
Tests: `cli.sheet_ordinary_walls`, `core/model/src/sheet/pick_walls_tests.rs`,
`core/model/src/sheet/pick_tests.rs` (a bend's name of a roll's arc and of a
lofted flange's fold: `a_developed_folds_name_says_where_it_lies_on_the_body`)
and the unit tests of `pick.rs` (`along`;
`a_wall_on_a_joined_cap_of_coplanar_panels_is_its_panels_boundary`).


### Feature definitions > Mirrors and patterns of sheet metal bodies

A `mirror` or a pattern of bodies (`objects: {type: bodies}`) whose body
is a valid sheet metal body keeps the copies sheets
([docs/sheet-metal.md](../../../../docs/sheet-metal.md)):

- As a new body (`<pattern>.b<k>`): the copy takes the source's sheet
  state carried by the element's transform, its charts, bends, ports and
  straight-cut overlays moved with the material (a mirror turns each
  planar chart's material side with its plane). Its domains keep their
  identities (a sheet's domains are named per body), so later sheet
  features on the copy name the same panels as on the original, with the
  copy's body: `{"type":"sheet_fold","body":"F6.b0","panel":{"feature":"F3","slot":0},...}`.
  The copy's faces keep the copy's names (`F6:inst1(F3:sheet_back(0))`);
  `sheet_reference` reads the domain inside them. Fold, Flange, Cut,
  Unfold and the Flat Pattern work on it.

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

Sheet faces are named by their domains: `sheet_front(<slot>)` and
`sheet_back(<slot>)` for a panel (`F3:sheet_front(0)`), `sheet_bend_front` and
`sheet_bend_back` for a bend, and `sheet_side<slot>(<curve>)`
(`sheet_bend_side<slot>(<curve>)` on a bend) for the wall along a boundary
curve, whose key is `<S>:sheet_curve(<segment>)` for a sketch curve or
`<G>:sheet_curve(<slot>)` for a generated one; the source curves' aliases stay
on the walls. A picked face or edge is turned into the reference a sheet
feature stores by [`sheet_reference`](#sheet_reference).

#### Sheet-metal bodies > Boundary references

A boundary is `{panel:{feature,slot},curve:SheetCurveId}`. Sketch curves use
`{type:"sketch",sketch:"F2",segment:"c2[c1,c3]"}`; generated curves use
`{type:"generated",feature:"F4",slot:13}`. Optional `piece` and directed
`range:{first,last}` disambiguate a split reference; an optional `at:[u,v]`
(a point of the panel's chart on the piece) chooses among fragments that
share both (a flange's pieces of one edge beside a partial flange:
[`sheet_flange`](#sheet_flange)). A missing or ambiguous reference fails
instead of choosing the first or nearest boundary. The graph records
full-side coplanar adjacency even when the kernel merges physical caps. A
picked wall or edge gives its boundary through
[`sheet_reference`](#sheet_reference).

#### Sheet-metal bodies > The sheet-metal command UI

The Sheet Metal commands, the browser's Sheet Metal folder and the Flat
Pattern export use [`sheet_reference`](#sheet_reference),
[`sheet_seam`](#sheet_seam), [`sheet_corner_edges`](#sheet_corner_edges) and
[`sheet_bodies`](#sheet_bodies), and a Face may bring rules of its own
([`sheet_face`](#sheet_face)). The application's side:
[app/COMMANDS.md](../../../../app/COMMANDS-2.md#sheet-metal).

### Feature definitions > sheet_bend

| Field | Meaning |
|---|---|
| `body` | The stationary sheet body. |
| `moving_body` | The moving sheet body; omitted: `body`. |
| `stationary`, `moving` | The two straight boundaries, in the boundary form `{panel, curve}` (with `piece`, `range`, `at` where needed), as `sheet_reference` answers a picked edge. |
| `angle` | The signed bend angle, nonzero and at most 180 degrees (`sheet bend angle must be nonzero and at most 180 degrees`); a double bend's at most 90 degrees. |
| `port_mode` | `virtual_sharp`, `tangent_ports` or `double`; omitted: resolved from the two bodies and saved. |
| `radius` | Overrides the rules' inside radius. |
| `relief` | A bend relief as a flange takes it, `slit` (Tear) included; it cuts nothing, as no end of a Bend's bend lies inside material. |
| `allowance` | The bend's own allowance in place of the rules': any of the [allowance methods](#allowance-methods), its slots under `allowance.`; a `crease_table` without rows picks the rules' rows in its own `direction` (and `flute`) ([A fold's own allowance](#a-folds-own-allowance)). |
| `fixed` | Double bend only: the boundary whose panel stays whole, `stationary` (default) or `moving`. |
| `shape` | Double bend only: `angle` (default), `fix_edges`, `degrees_45`, `degrees_90`, `full_radius`. |
| `extend` | Double bend only: `aligned` or `perpendicular`, for boundaries of different spans. |

### Feature definitions > sheet_extend

- `boundary` names the edge as a flange's does (the `sheet_reference`
  answer of a picked wall or edge: `panel`, `curve`, and `piece` where the
  curve has several); `distance` is a value above zero (an expression or a
  parameter, editable).

### Feature definitions > sheet_corner_chamfer

- **Corners.** Each corner is `{panel, incoming, outgoing}`: two boundaries
  that follow the directed material contour and meet at one vertex
  (`sheet_corner_edges` and `sheet_reference` answer them for picked
  edges). Optional `incoming_piece` / `outgoing_piece` disambiguate source
  pieces. All corners of one feature are found on its input sheet.

### Feature definitions > sheet_corner_seam

- `edges` names one straight boundary of each wall (the boundary form a
  Flange takes, from `sheet_reference`): the ends of the two walls that
  face each other, the first wall first. The corner's line is where the
  planes of the walls' outside surfaces (each wall's surface away from the
  other wall) meet.

### Feature definitions > sheet_rip

Modes (`mode`):

- `single_point`: from a point of the face's straight boundary `edge`,
  square to the edge, across the face. The point is:
  - `point`: a vertex, a sketch point or a construction point (any point
    reference, [References to geometry](core.md#references-to-geometry)),
    taken square onto the edge's line in the face's plane; the rip runs
    through that place and follows it when the model changes;
  - `at`: a point picked on the edge itself, how far along the edge it lies,
    0 at its start and 1 at its end as the face's outline runs, so it keeps
    its place on the edge when the edge changes length (`sheet_reference`
    on a wall picked with `at` answers it as `along`);
  - neither: the edge's middle.

### Feature definitions > sheet_contour_flange

- `extent`: the part of the edge the section runs along (none: the whole
  edge). Distances along the edge are measured in its own direction, as a
  flange's offsets are (the `sheet_reference` answer's `axial` start and
  end):
  - `{"type":"offsets","start":s,"end":e}`: all but `s` at the edge's start
    and `e` at its end (Offsets from the Ends); neither negative;
  - `{"type":"width","width":w,"from":ref,"reverse":false}`: `w` (above 0)
    from a point: where `from` (a point: a vertex, a sketch or construction
    point; or a plane crossing the edge: a planar face, a construction or
    origin plane) meets the edge, else where the section's plane crosses it,
    towards the edge's farther end from there (the nearer with `reverse`);
  - `{"type":"between","from":ref,"to":ref}`: between two such points or
    planes, a point taken at its foot on the edge's line.

### Feature definitions > sheet_unfold

| Field | Meaning |
|---|---|
| `body` | the sheet-metal body |
| `stationary` | the panel that stays fixed: a planar panel, or with `bends` empty a curved panel |
| `stationary_at` | optional; with `bends` arcs of a contour roll, the point `[x, y]` of the roll's blank (mm along it and across it) whose region of the roll stays fixed, as [`sheet_reference`](#sheet_reference) answers a pick (`blank_at`); left out, the roll's start stays ([chosen arcs of a Contour Roll](#unfold-of-a-contour-rolls-chosen-arcs)). Of no effect otherwise |
| `bends` | the distinct bends to open; empty: the curved `stationary` panel is laid flat |

### Queries > sheet_corner_edges

The thickness edge each corner of a `sheet_corner_round` or
[`sheet_corner_chamfer`](#sheet_corner_chamfer) (the form
[`sheet_reference`](#sheet_reference) answers, pieces included) lies on in the
body at the marker, in the corners' order: `{"body": "F3.b0", "edges":
["E{F6:sheet_bend_side0(F6:sheet_curve(40))|F6:sheet_side0(F5:sheet_curve(c2[c1,c3]))}"]}`.
It is the body's edge between a wall along one of the corner's curves and
another wall, of the same panel for a corner between two walls, or the side of
a bend for a corner beside a bend (whose tangent line to the bend has no wall),
that `sheet_reference` names as that corner (the edge's middle choosing among
pieces). A wall that an Extrude, a Hole, a Combine or another ordinary feature
left in the sheet carries that feature's name (`F5:side(c1)`) until a sheet
feature builds the body again: a corner at such a wall is the edge that runs
through the thickness there, named as the body names it
(`E{F5:side(c1)|F5:side(c4)}`), the edge `sheet_reference` answers with that
corner. A corner the body has no edge for is `null`: one the feature's own
round or bevel took away (asked after it), or curves that do not meet. Where
the kernel lists no edge between two walls of the body, a corner between two
walls is the edge named after the walls of its curves. A body that is no sheet
at the marker fails, as for `sheet_reference`. The command UI asks it when it
edits a Corner Round or Corner Chamfer, once the timeline is rolled back to the
feature, so the view highlights the corners where the feature finds them
([app/COMMANDS.md](../../../../app/COMMANDS-2.md#sheet-metal)). It is an MCP
read-only query.

### Sheet process profiles > Unfold and Refold of a Contour Roll

- **Unfold with no bends** (`sheet_unfold`, `bends` empty) on a Contour
  Roll of its own lays the whole roll flat, as its Flat Pattern lays it:
  the roll's chart keeps its material coordinates (its arcs opened at their
  developed lengths) in the plane touching the roll where its blank starts,
  and the sheet records the rolled chart for the Refold (`opened_panels`).
  `stationary` is the roll's panel (`{"feature": <roll>, "slot": 0}`, which
  the `sheet_reference` query answers for the roll's front and back faces).
  The flat sheet then takes the other sheet metal features as any flat
  sheet does.

### Insert Sheet Parts > Unfold of a Contour Roll's chosen arcs

- **Picking an arc.** The `sheet_reference` query on a front or back face
  of the roll (`<roll>:side(c<k>)`) answers the roll's panel as `domain`
  and, where the pick lies on an arc, that arc as `bend`: a face of an arc
  of the section is that arc wherever it is picked; on a face of a line of
  the section, about an axis the turn, along a path the path's arc the
  point `at` lies on (no `bend` on a straight run, or without `at`). The
  bend's own face name (`<roll>:sheet_bend_front(<slot>)`) answers the
  same, with where the arc lies on the body, so that an edit loads it as a
  face the body has. An arc of the section is also answered as `fold` (a
  Sheet Cut's Across Bends) with its `face`. A path's arc and the turn
  about an axis have no `fold`, and the turn is no bend of the Flat
  Pattern; they are answered with `face`, the front face of a line of the
  section (the one that rises most along the axis or the path plane's
  normal), and `at`, a point of it on the arc where the blank has material:
  a pick of that face at that point is the same arc.
