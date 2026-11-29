{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "sheet_process",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/sheet_process.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/sheet_process.json)

Sheet process profiles

## Native reference text

## Sheet process profiles

A sheet part's **process profile** says what it is made of and how: its
sheet rules hold it with the rules that go with it (the allowance method,
the kerf, the flute). Process-specific logic lives in the profile
(`core/model/src/sheet/process.rs`): the commands it offers, its output
layers and its joint defaults.

- `metal` (the default): folds with a bend allowance; hems and reliefs.
- `board` (cardboard, corrugated board, folding carton, corrugated
  polypropylene): folds at creases, with a crease table or a measured
  allowance or deduction per fold; glue flaps, standard boxes, die lines.
- `laser_sheet` (plywood, MDF, acrylic): plates are ordinary solids of the
  sheet's thickness joined by finger joints, T-nut slots or mortises and
  tenons; the one bend it has is a kerf bend (a living hinge).

```json
{"cmd":"add_feature","def":{"type":"sheet_rules","process":"board","flute":"C",
 "thickness":4,"bend_radius":0.5,
 "allowance":{"type":"crease_table","rows":[
   {"thickness":4,"flute":"C","direction":"across","deduction":3.2},
   {"thickness":4,"flute":"C","direction":"along","side":"inner","allowance":5.1}]},
 "kerf":0.1,"reference_side":"front",
 "bend_relief":{"type":"round","width":1,"depth":2},
 "corner_relief":{"type":"round","width":1,"depth":2}}}
```

`process` is `metal`, `board` or `laser_sheet`; left out, the rules'
component's material gives it: the material's own `sheet_process`
(`create_material` and `edit_material` take it, null takes it away), else
its class's (metal for Metal, laser sheet for Wood and General Plastic),
else metal. Board is never guessed from a class: a board material says so
by its `sheet_process`.
`kerf` (mm, at least 0, default 0) is the width the cutting beam takes
away: Cut sheets compensate for it, and a kerf bend's slits take it as
their width. `flute` names the board's flute for the crease table.

### Allowance methods

Every method gives a fold an effective K-factor, the neutral surface's
place in the thickness, so the fold engine, Unfold and the Flat Pattern
develop each the same way. A measured value is of a 90 degree fold; other
angles use the same neutral radius (`allowance / (pi / 2)`), so the K-factor
is `(allowance / (pi / 2) - r) / t`.

- `{"type":"k_factor","k":0.44}`: K in `[0,1]`.
- `{"type":"bend_allowance","allowance":3.5}`: the measured flat length of
  a 90 degree fold.
- `{"type":"bend_deduction","deduction":0.2}`: the measured deduction of a
  90 degree fold; the allowance is `2 (r + t) - deduction`. A nearly sharp
  crease (a deduction close to 0) needs more than K = 1 gives: the neutral
  surface then lies outside the material, which the fold engine takes (the
  kernel maps the bend's chart by any positive neutral radius). A
  deduction for which the fold develops to 0 mm or less is refused in
  words ("the measured fold gives no bend allowance: …").
- `{"type":"crease_table","flute":"C","direction":"across","rows":[…]}`:
  each row is `thickness`, optional `flute`, `direction` (`along` or
  `across` the flutes, `any` when left out), `side` (`inner` when the
  sheet's front ends up inside the fold, `outer`, `any`) and exactly one of
  `allowance` and `deduction` (of a 90 degree fold). A fold takes, among the
  rows whose flute (the table's, else the rules' `flute`), direction and
  side match (a row's missing flute and `any` match everything), the one
  of the nearest thickness, a more specific one first. A fold closing
  towards the front (a negative angle) is `inner`. A table needs rows; a
  row with both values or neither fails the rules. No row for a fold is
  refused in words ("the crease table has no row for a fold of 4 mm board
  of flute C across the flutes with the front outside the fold").
- `{"type":"kerf_bend","slit_length":20,"gap":3,"pitch":1.5}` (optional
  `slit_width`, else the rules' `kerf`): a living hinge, below.

Rule slots are `allowance.k`, `allowance.allowance`, `allowance.deduction`,
`allowance.rows[i].thickness|allowance|deduction`,
`allowance.slit_length|gap|pitch|slit_width` and `kerf`: ordinary
parameters (K is unitless, the rest lengths).

### A fold's own allowance

`sheet_flange`, `sheet_bend` and `sheet_fold` take `allowance`, any of the
methods above, in place of the rules' for that fold (a per-bend override,
its slots under `allowance.`). A `crease_table` without rows picks the
rules' rows in its own `direction` (and `flute`, when it names one):

```json
{"type":"sheet_fold","body":"F3.b0","panel":{"feature":"F3","slot":0},
 "line":{"sketch":"F4","curve":"c1"},"stationary_side":"left",
 "angle":1.5707963267948966,"allowance":{"type":"crease_table","direction":"along"}}
```

### Commands by profile

`{"query":"sheet_process"}` (optional `component`, the active one when
left out; MCP read-only) gives the profile of the component's newest sheet
rules at the marker, else of its material, and the commands the profiles
filter:

```json
{"component":"C0","rules":"F1","process":"board","label":"Board","source":"rules",
 "commands":[{"command":"sheet.corner_relief","available":false,
   "reason":"Corner reliefs are for metal sheet; this part's sheet rules are for board."},
  {"command":"sheet.glue_flap","available":true}, …]}
```

`source` is `rules`, `material` or `default`. Without sheet rules every
command is available. The reason is in words, as the disabled command's
tooltip shows it. Filtered: Corner Relief and Hem (metal); Glue Flap, Standard Box
and Export Die Line (board); Finger Joint, T-Nut Slot, Kerf Bend and Flat
Pack (laser sheet). The other sheet commands are offered
for every profile.

`sheet_bodies` adds `allowance` (the method's type), `process` and `kerf`
to each body; `k_factor` is null for another method than a K-factor.

### Output layers

A profile writes each meaning on its preset's layer
(`OutputPreset::of`): metal `CUT_OUTER`, `CUT_INNER`, `BEND_UP`,
`BEND_DOWN`; board's die line `CUT` (outer and inner), `CREASE` and
`CREASE_REVERSE` (a fold whose inside is on the other side: a reverse
crease); laser sheet `CUT_OUTER`, `CUT_INNER`, `SCORE`, `ENGRAVE`.

### Finger Joint

```json
{"cmd":"add_feature","def":{"type":"finger_joint","bodies":["F1.b0","F2.b0"],
 "finger_width":12,"clearance":0.1}}
```

Laser-sheet plates that meet at an edge get alternating fingers along it
(`core/model/src/features/finger_joint.rs`). Plates whose faces lie along
the component's axes are planned exactly from their boxes, as below; plates
at any other angle from their slabs (each plate's largest planar face, its
axes and its thickness behind it): where two plates' solids overlap, the
overlap is divided along the line their planes meet on (the cross product
of their normals), each segment's slab, wider by the clearance as below,
kept to the overlap and cut from the plate that does not own it, a third
plate's overlap at a joint's end kept by the first of the three. Plates at
an angle that only touch, one's end on the other's face, are joined where
the end meets the face: the end plate's slab carried on past its end runs
into the other plate there, and the end plate grows its fingers into it as
for touching plates below. Plates that neither overlap nor touch are
refused in words ("the plates do not meet: …"). Two plates meet where their boxes
overlap (a corner prism: each plate drawn to the outside of the joint) or
touch (one plate's end against the other's face). The joint's region is
the overlap, or for touching plates the end's footprint taken through the
other plate's thickness, and runs along its longest side. Its length is
divided into fingers of `finger_width` (default 2.5 times the joint's
thickness): the odd count nearest to the length over the width (the larger
on a tie), or `count` when given. The first plate in `bodies` (the second
with `flip`) takes the fingers at both ends of an odd count; `end_margin`
(default 0) keeps that much at each end whole for it. Each plate's fingers
keep their size and the other plate's slots are wider by `clearance`
(default 0.1 mm) on each side along the joint, so every finger has the
clearance on both sides. Touching plates: the end's plate grows its
fingers into the other plate, which loses them with the clearance. With
more than two bodies every pair that meets is joined; where three plates
meet (a box's corner) the part of the joint inside the third stays with
the plate listed first of the three. Both bodies keep their ids. Refused
in words: fewer than two plates, "the two plates do not meet: …", a count
that is not a whole number from 1 to 1000, "the fingers (… mm) are too
narrow for the clearance of … mm on each side", a plate its slots cut
apart. Slots are `finger_width`, `count`, `clearance` and `end_margin`
(the count unitless). Volumes with OCCT: `cli.sheet_laser_joints`.

### T-Nut Slot

```json
{"cmd":"add_feature","def":{"type":"t_nut_slot","body":"F7.b0","face":"F7:side1",
 "mating_body":"F8.b0","screw_diameter":3,"slot_length":12,"nut_width":5.5,
 "nut_thickness":2.4,"nut_distance":6}}
```

The screw-and-nut joint of laser sheet, beside Mortise and Tenon's tab and
slot (`features/t_nut_slot.rs`): a slot `screw_diameter` plus the
`clearance` (default 0.1 mm) on each side wide and `slot_length` deep from
the planar end face, a pocket `nut_width` plus the clearance on each side
across it and `nut_thickness` plus the clearance on each side deep, its
near side `nut_distance` from the face, both through the plate's thickness;
in `mating_body` (optional) the screw's hole, a cylinder of the slot's
width along the face's normal through that plate. The face's axes are
Mortise and Tenon's (x along its longest straight edge). `count` slots
(default 1) lie in the middles of equal shares of the face's length.
Refused in words: a face that is not planar, "the nut must be wider than
the screw", "the nut's pocket reaches past the slot's end: make the slot
longer", slots that do not fit along the face.

### Cut sheets: kerf compensation and nesting

`add_cut_sheet` and `edit_cut_sheet` take `kerf` (mm, 0 to 10; 0 or left
out: none); the `drawing` query of a cut sheet gives it. `export_cut_sheet`
moves each loop's path half the kerf away from the material, outer loops
out and holes in (`cut_sheet::kerf_compensated`: each loop flattened, its
edges moved along their normals, corners mitred, a mitre longer than four
times the offset bevelled), so the beam leaves each part at its size.

```json
{"cmd":"nest_cut_sheet","drawing":"CutSheet1","gap":5}
```

`nest_cut_sheet` (and `add_cut_sheet` with `"nest": true`) places every
part by simple automatic nesting (`cut_sheet::nest`): each turned so that
its longer side lies along the sheet's width when it fits so, then in rows
from the sheet's lower left corner, the tallest first, `gap` (default 5 mm)
apart and from the edges. Parts that do not fit on the sheet are warned
about as before. One undo step, "Nest the parts of CutSheet1".

### Kerf bends (living hinges)

```json
{"type":"sheet_fold","body":"F3.b0","panel":{"feature":"F3","slot":0},
 "line":{"sketch":"F4","curve":"c3"},"stationary_side":"left",
 "angle":1.5707963267948966,"position":"bend_line",
 "allowance":{"type":"kerf_bend","slit_length":20,"gap":3,"pitch":1.5}}
```

A kerf bend is laser sheet's one bend: a Fold (or Flange or Bend) whose
allowance, its own or the rules', is `kerf_bend`. Its neutral surface lies
in the middle of the thickness (K 0.5), so the strip unfolds to its
mid-thickness length. Its radius is at least the lattice's least,
`t p / (2 w) - t / 2` (`SlitLattice::min_radius`: a row's slit, `w` wide,
closes at most by its width, so the inside surface may shorten by at most
`w / p`); a fold without a radius of its own takes the larger of the
rules' radius and that least, and a smaller radius of its own is refused
in words ("the kerf bend's radius (5 mm) is smaller than its slit lattice
bends to (6.5 mm): space the slits closer or widen them"). `w` is the
lattice's `slit_width`, else the rules' `kerf`; without either the bend is
refused. The bend's record carries the lattice (`lattice` of the
`sheet_state`'s bend), and its Flat Pattern bend (`flat_pattern`'s
`bends[].slits`) has the slits in place of reliefs and its centre line:
rows `pitch` apart across the developed strip (as many as fit, centred),
each row's slits `slit_length` long with `gap` between them and from the
strip's material ends (its chords: openings of the strip are kept), every
other row shifted by half a period, pieces shorter than the gap left out.
The Flat Pattern DXF writes the slits on the inner cut layer. OCCT:
`cli.sheet_kerf_bend`.

### Flat Pack

```json
{"cmd":"add_flat_pack","body":"F1.b0","thickness":6,"finger_width":15,"width":1000,"height":600}
```

`add_flat_pack` turns a box solid into the six plates of a laser-cut
box: the `flat_pack` feature (`features/flat_pack.rs`) and a cut sheet with its
plates nested (`add_cut_sheet` with `nest`), one undo step "Flat Pack".
The answer has the feature's `uid`, its `bodies`, the cut sheet's
`drawing` and its `warnings`. `width`, `height` and `kerf` are the cut
sheet's.

```json
{"type":"flat_pack","body":"F1.b0","thickness":6,"finger_width":15,"clearance":0.1}
```

The body must be a rectangular block along the component's axes (its
volume that of its box; else refused: "Flat Pack takes a box: …"). Its box
is the outside of the flat pack, or with `inside` the room inside it. The
plates are the bottom, the top, the front (smallest y), the back, the left
(smallest x) and the right, the bodies `F<feature>.b0` to `.b5` in that
order, each drawn to the outside of its edges, with Finger Joint's plan at
every edge (a corner of three plates kept by the first in that order); the
block is removed. `finger_width` defaults to 2.5 times the thickness,
`clearance` to 0.1 mm. A side not longer than twice the thickness is
refused. OCCT: `cli.sheet_flat_pack`.

### Standard boxes

```json
{"cmd":"add_standard_box","style":"fefco_0201","length":300,"width":200,"height":150,
 "board":"c_flute"}
```

A board box of a standard style from its options (`sheet_process.rs`):
board rules (`process` `board`, a measured `bend_deduction`), the blank's
outline as a sketch, its creases as another, a Face of the blank and a
Fold at every crease, and the Flat Pattern item; one undo step "Standard
Box". The answer names the `rules`, `outline`, `creases`, `face`, `body`
and `folds`. `length`, `width` and `height` are inside sizes, mm. The board
is `board`, one of `sheet_process`'s `boards` (folding carton 0.5 mm, E, B,
C flute and BC double wall corrugated board, corrugated polypropylene 3, 4
and 5 mm), whose thickness, flute and crease deduction are taken unless
`thickness`, `flute` or `deduction` are given (the deductions are starting
values: calibrate them from a folded sample); without a board, `thickness`
is needed and the deduction defaults to the thickness. `radius` (the
creases' inside radius) defaults to an eighth of the thickness,
`glue_flap` to 30 mm, `tuck` to a third of the height, at most 20 mm.
`"folded": false` leaves the blank flat with its creases.

Styles: `fefco_0201`, the regular slotted box (four flaps at each end,
each half the width deep less the thickness); `ecma_a20`, the reverse tuck
end carton (a closing panel with its tuck at the top of one long side and
at the bottom of the other, dust flaps on the short sides: its tuck and
lock flaps). The blank (`blank`): the four side panels along x (short,
long, short, long) and the glue flap after the last; creases fold at their
middle, so two creases are a wall's straight plus one allowance apart; the
long panels' end creases lie a thickness further out than the short
panels', so their flaps fold over the short panels'; the glue flap folds
under the first panel's free edge and touches it inside; slots between
the flaps are a thickness wider than the creases' strips. The folds run:
the short panels' flaps, then the long panels' (a stack outermost first,
tucks before their closing panels), the glue flap, then the walls from the
far end, so that each crease lies on the flat remainder of the blank's
panel when it folds and no earlier bend's seam lies past a crease outside
its ends (a fold refuses that). The slots reach half a crease strip into
the band, and the walls' creases run past the blank at both ends, through
the slots, so the whole side past a wall's crease folds with it. Sheets
that lie against each other in the folded box keep a seam gap (a tenth of
the thickness, at least 0.05 mm), since a sheet body holds no two walls
touching over a face: the long panels' flaps over the short panels', the
glue flap inside the first panel, a tuck inside its wall. The first
panel's flaps keep half a slot off its free edge, the glue flap and its
crease a thickness clear of the flaps' creases, and a tuck end's dust flaps
clear of the tucks. Flaps that touch each other or a panel
(the glue flap, a tuck inside the opposite wall) build: `cli.sheet_board_box`
and `cli.sheet_board_polypropylene` fold and unfold both styles. Its options
are kept in its rules (`standard_box`: style, sizes, board and the rest but
`folded` and `component`), so the box is a part with options:

```json
{"cmd":"edit_standard_box","rules":"F1","height":200}
```

`edit_standard_box` makes the box's rules, blank outline and creases again
from its options with those given changed (null takes an option away),
one undo step "Edit Standard Box"; its Face and Folds name the same curves
and follow. Options that change the blank's shape (another style) are
refused: "these options change the shape of the box's blank: make the box
again". With `"component": true`, `add_standard_box` makes the box in a new
component of its own, activated (`FEFCO 0201 Box`, `ECMA A20 Carton`): a
part to save into a library; the answer names it as `component`.

A **Glue Flap** is a Flange whose wall is tapered, as glue flaps are:

```json
{"cmd":"add_glue_flap","taper":15,"inset":2,"def":{"type":"sheet_flange","body":"F3.b0",
 "boundary":{"panel":{"feature":"F3","slot":0},"curve":{"type":"sketch","sketch":"F2","segment":"c6[c5,c7]"}},
 "angle":1.5707963267948966,"length":{"mode":"tangent","value":30},"position":"inside"}}
```

`add_glue_flap` makes the flange's profile sketch on its wall
(`sheet_flange_profile`), turns its rectangle into a trapezoid (its root
along the edge `inset`, default 0, in from each end, its sides slanting in
by `taper` degrees, default 15, 0 to 60) and adds the flange with that
`profile`, one undo step "Glue Flap"; the answer has the flange's `uid` and
its `profile`. A taper and inset that leave no flap are refused in words.
OCCT: `cli.sheet_glue_flap`; a **reverse crease** is a fold whose inside is on the
sheet's back: its crease row is matched as `inner`/`outer` by its side, and
the die line writes it on `CREASE_REVERSE`.

### Die lines

```json
{"cmd":"export_die_line","body":"F4.b0","path":"box.pdf"}
```

Writes a sheet's Flat Pattern as a die line: `dxf` with the layers of its
profile's output preset (board: `CUT`, `CREASE`, `CREASE_REVERSE`; for
cutting tables), or `pdf` (a page at 1:1 with a 10 mm margin: cuts solid,
creases dashed, reverse creases chain-dotted). The format is `format` or
the path's extension. The answer has `path`, `format`, `body`, `process`
and the DXF `layers` with their entity counts. A sheet without a valid
Flat Pattern is refused with its reasons. CF2 is not written yet.

### Marks, profile layers and Flat Pack editing

A cut sheet's part takes `marks` (`add_cut_sheet_parts` with the parts,
`edit_cut_sheet_part` in place of the part's): `[{"sketch":"F9","kind":"engrave"}]`,
`kind` `engrave` or `score`. Each sketch's curves and text outlines
(construction curves left out) are laid on the part along the face it is
seen along (on a Flat Pattern part, in its fixed panel's plane, mirrored
for a back view) and placed with it; `export_cut_sheet` writes them on the
part's profile's engrave and score layers (`ENGRAVE`, `SCORE` for laser
sheet and metal; `PRINT`, `SCORE` for board) and as SVG layers. A Flat
Pattern part's bend lines take its profile's bend layers (`BEND_UP` and
`BEND_DOWN` for metal, `CREASE` and `CREASE_REVERSE` for board, `SCORE` for
laser sheet), and a kerf bend's slits are cut on `CUT_INNER` in place of its
line. A part's profile is its body's sheet rules', else its component's
material's, else metal. The Materials window's **Sheet Process** (By Class,
naming the class's, or Metal, Board, Laser Sheet) sets a material's
`sheet_process` (`edit_material`). `export_die_line` takes `marks` too, laid on the
Flat Pattern's fixed panel.

A Flat Pack is edited as any feature (`edit_feature`), its plates made
again; its cut sheet keeps its parts.
