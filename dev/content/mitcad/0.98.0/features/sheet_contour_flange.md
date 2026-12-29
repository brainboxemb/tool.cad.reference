{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "sheet_contour_flange",
  "type": "reference",
  "url": "/mitcad/0.98.0/features/sheet_contour_flange.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.98.0/features/sheet_contour_flange.json)

Feature definitions \> sheet\_contour\_flange

## Native reference text

### sheet_contour_flange

Contour Flange on an edge: the walls and bends of a sketched cross-section
added to an existing sheet along a straight free edge, as one feature on the
same body, with the sheet's rules (its thickness, bend radius, allowance and
reliefs). The Contour Flange command (Sheet Parts › Create, after Flange)
makes it when an edge is picked; without an edge the same section with a
distance is a [sheet_contour](#sheet_contour), a new sheet body.

```json
{"type":"sheet_contour_flange","body":"F3.b0",
 "boundary":{"panel":{"feature":"F3","slot":0},"curve":{"type":"sketch","sketch":"F2","segment":"c2[c1,c3]"}},
 "sketch":"F4","curves":["c1","c4"],
 "extent":{"type":"offsets","start":4,"end":6},"radius":3}
```

- `body`: the sheet body.
- `boundary`: the edge the section starts on (the Flange form, from the
  [sheet_reference](#sheet_reference) query of a picked edge or side face);
  straight and free, on a flat face of the sheet.
- `sketch` and `curves`: the cross-section, sketch lines joined end to end
  into one open chain, listed in any order. The sketch lies in a plane at
  right angles to the edge that crosses it, and the chain starts on the edge:
  on its corner line on the panel's front surface or on its back surface
  (within 0.001 mm). That surface is the one the chain stands for, carried on
  through the bends: each corner, the first one where the chain leaves the
  panel among them, is the virtual sharp of a bend of the rules' radius (or
  `radius`), and the material stays on the panel's side of the chain. A bend
  towards the panel's back has its front outside: on the front the chain is
  set back from its corners by the outer setback `(r+t) tan(a/2)`, on the
  back by the inner one `r tan(a/2)`, and the other way round for a bend
  towards the front. Line `k`'s wall is its length less the setbacks at its
  two ends; the first bend's tangent line lies its setback inside the panel,
  which is cut back to it, as Flange's position Inside (outer setback) or
  Outside (inner setback) cuts.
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

  A joint origin is its plane, a derived part's mount frame a point, its
  origin. `"from_point": true` and `"to_point": true` beside `from` and `to`
  read a joint origin as a point too, as a
  [flange's picks](#flange-sizes-from-picked-geometry) do: Convert to
  Features sets them where a joint origin takes a frame's place.
- `relief`: the bend relief at an end of the span inside the edge, in place
  of the rules' bend relief, as a flange's offset end gets; it takes the
  same types as a flange's, `slit` (Tear) among them (the bend reliefs are
  in [sheet_rules](#sheet_rules)). An edit to a Tear:

  ```json
  {"cmd": "edit_feature","uid":"F13","def":{"type":"sheet_contour_flange",
   "body":"F3.b0","boundary":{...},"sketch":"F7","curves":["c9","c11"],
   "extent":{"type":"offsets","start":35,"end":50},
   "relief":{"type":"slit","width":0,"depth":0}}}
  ```
- `radius`: the bends' inside radius in place of the rules'; above 0.
- `boundaries`, `miter`, `corner_gap`, `corner_miters`: further edges and
  their corners (below).
- `length`, `lines`, `position`: what the lines' lengths are and where the
  first bend lies on the edge
  ([Contour Flange by Tangent Length](#contour-flange-by-tangent-length)).

The bends are the feature's bend slots `0, 1, …` (strip curves `40 + 100 k`),
the walls its panel slots (curves `50 + 100 k`, the root `53 + 100 k`, the
far end `51 + 100 k`), exactly as a flange's: the sheet unfolds, refolds and
lays flat with them, and its Flat Pattern draws their bend lines. A section
of one line is a flange of that angle and wall in every respect. A Contour
Flange that covers only part of a straight edge (offsets, a width, limits)
leaves the rest of the edge as free stretches, named by `piece` and `at` as
beside a partial flange ([sheet_flange](#sheet_flange)); the Contour Flange
panel keeps the boundaries it loaded when the feature is edited.

**Sizes in the view.** The preview of a Contour Flange on one edge (a
section of one line or several) reports `flange_sizes` as a flange's sizes
in the view ([sheet_flange](#sheet_flange)): `start` and `end` with Offsets
from the Ends, and `relief_width` and `relief_depth` of the relief beside
its first bend's end (its own or the rules', none for a Tear); no `angle` or
`length`, the section's angles and lengths being its sketch's dimensions.
The panel draws them as Flange's. A Contour Flange on several edges reports
none of these. Where a line is measured by its Tangent Length, `lines` gives
every line's finished straight
([Contour Flange by Tangent Length](#contour-flange-by-tangent-length)).

The Contour Flange panel says for each picked edge that takes no flange what
it is (curved, through the thickness at a corner, on a bend, not along the
outer side of a flat face), numbered when there are several
(`flangeEdgeRefusal` in `app/commands/SheetCommands.cpp`).

Refused in words, the sheet left as it was: a curve that is not a line,
lines that branch, do not join into one chain from the edge or close (`The
cross-section's lines are not joined end to end into one chain from the
edge.`); a line listed twice, a line no longer in its sketch, a line with no
length; a sketch not at right angles to the edge or a plane that misses it; a
section that does not start on the edge (or does twice); a first line in the
face's plane, two lines in one line, a bend of 180 degrees, a line too short
for its setbacks (by its number in the section, its length and what the bends
take); a face less deep than the first bend starts inside it; an edge that is not straight on a flat face (`A contour
flange goes on a straight edge of a flat face of the sheet.`); offsets or
limits that leave no width of the edge (`The contour flange's limits leave no
width of the edge: set them apart along it.`), or a width that runs past an
end of it; negative offsets, a width or radius not above 0; the same edge
twice among `boundary` and `boundaries`; a lofted flange's sheet; a contour
roll's sheet.

#### Contour Flange on an edge: chains and loops of edges

```json
{"type":"sheet_contour_flange","body":"F3.b0",
 "boundary":{"panel":{"feature":"F3","slot":0},"curve":{"type":"sketch","sketch":"F2","segment":"c2[c1,c3]"}},
 "boundaries":[{"panel":{"feature":"F3","slot":0},"curve":{"type":"sketch","sketch":"F2","segment":"c1[c4,c2]"}},
               {"panel":{"feature":"F3","slot":0},"curve":{"type":"sketch","sketch":"F2","segment":"c3[c2,c4]"}}],
 "sketch":"F4","curves":["c1","c4"],"corner_gap":1,
 "corner_miters":[{"edges":[0,1],"miter":"earlier_runs_past"}]}
```

`boundaries` are further straight free edges. The section runs along all of
them and covers each edge whole: an `extent` with `boundaries` is refused (`A
contour flange on several edges covers each edge whole: choose Edge for its
width.`). As for a Flange on several edges ([sheet_flange](#sheet_flange)),
the edges need not make one chain or loop: each chain, loop or lone edge
gets its walls in the one feature, a lone edge's ends free; edges connected
at their ends are mitred (below), and the rules' corner reliefs apply at
their corners. More than two edges at one corner, or edges that leave a
corner the same way, are refused with the messages a Flange on several
edges gives.

- The section is drawn on the first edge (`boundary`), as on one edge; each
  further edge gets the same bends and walls, set back from the edge as the
  first edge's are.
- **Mitred at every corner.** Each step (a line's bend and the wall after it)
  is cut at a corner as a flange's one wall on several edges is
  ([sheet_flange](#sheet_flange)): `bisect` (the default `miter`) on the
  plane bisecting the corner, half the `corner_gap` (none: the thickness;
  not negative) off it on each side; a wall cut square to its surfaces where
  the plane meets the surface that reaches further, a bend ending square
  where all its material clears the plane. The same section on two edges of
  one face meets on that plane, so the later walls (a lip running outwards
  over the corner, a return) are cut on it too, past the edges' ends where
  they reach out. A later bend also stays within the walls on either side of
  it, so both carry it whole; a wall's far end beyond the bend after it is
  free.
- **Miter and shape per corner.** `miter` for all corners, or `corner_miters`
  (the Contour Flange panel's Corners list, as Flange's):
  `[{"edges":[a,b],"miter":"earlier_runs_past"}]`, `a` and `b` the edges'
  indices (0 the `boundary`, 1 the first of `boundaries`), with an optional
  `shape` (`miter`, `trim_to_bend`, `weld_gap`). Where one wall runs past the
  other, each step's walls do so (the earlier edge's to the other's outer
  surface, the other's ending the gap short of its inner surface). Walls of a
  later step that lie in one plane (the outward lips of a hat section) can
  meet only on the bisecting plane, and are bisected at such a corner
  whatever its miter or shape; Trim to Bend and the rules' corner relief at
  flange corners open the first bends, at the face, as Flange's.
- **Ids.** The bends of the `k`-th of `n` edges are the feature's bend slots
  `k + n s` for the section's step `s`, its walls the panel slots of the same
  numbers (curves `100` per slot as a flange's: the root `53`, the far end
  that carries the next bend `51`, the far end beside that bend `54` and
  `57`), so the first step keeps a flange on several edges' ids. The corner
  gap between the walls of each step is recorded, for a later flange on
  their edges.
- **Refused in words,** the sheet left as it was: a corner whose walls in one
  plane would touch (a Corner Gap of 0 with lips in one plane: `Walls of the
  flange that lie in one plane need a Corner Gap above 0 where they meet`); a
  corner gap that leaves no room for a further bend, or leaves a wall short
  of the bend after it; a corner of `corner_miters` naming edges the feature
  does not have, or the same edge twice (`A corner of the contour flange
  names edges it does not have; a corner is two different edges of the
  flange.`), or edges that do not meet; the refusals of a flange on several
  edges and of a contour flange on one edge.

Code: `core/model/src/features/sheet_contour_flange.rs` (the definition,
`corner_miters`), `core/model/src/sheet/folded/contour_flange.rs` (the
section's bends and walls, then `bends::flange_section`, a flange whose
steps the section gives; a section of several lines on several edges goes
on to `flange_edges.rs`), `core/model/src/sheet/folded/flange_edges.rs`
(`flange_edges_section`, `section_chain`, each step's corner rules and spans
in `edge_flange`, the wall's far end in `wall_polygon`; the groups of edges
that meet none of each other in `apart`), `folded/flange_sizes.rs` (the sizes
in the view). Tests: `flange_sizes_tests.rs` (no kernel), the UI test
`tools/ui-sheet-contour-sizes-reported-test.sh`, `contour_flange_tests.rs`
beside it (the chain's order and refusals, the
setbacks on either surface); `flange_edges_tests.rs` (a wall's far end split
around the next bend and refused where a corner leaves it short; a later
bend at the far end of the wall before it);
`core/model-tests/sheet/src/sheet_contour_flange_tests.rs` (mock kernel,
which does not trim panels: the section on one edge and each width accepted,
the parameters, an edit of the section, save and reopen, the refusals; a
two-line section on three edges taken, a corner's own miter saved and
reopened, corners of edges the feature lacks refused);
`tools/cli/tests/sheet_contour_flange.json` (ctest
`cli.sheet_contour_flange`, OCCT:
analytic volumes, centres of mass and Flat Pattern areas of a 3 mm plate with
a two-line section over the whole edge, between offsets 4 and 6, a width and
two limits; the section edited; refusals; saved and reopened);
`cli.sheet_contour_flange_edges`
(`tools/cli/tests/sheet_contour_flange_edges.json`, OCCT: a 1 mm plate, a
section up 10 and 8 outwards along three edges and around all four, analytic
volumes, bounding boxes and Flat Pattern areas; one corner whose earlier edge
runs past; a Corner Gap of 0 refused; the rules' corner relief at flange
corners on the loop).
