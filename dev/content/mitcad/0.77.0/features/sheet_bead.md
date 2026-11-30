{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "sheet_bead",
  "type": "reference",
  "url": "/mitcad/0.77.0/features/sheet_bead.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.77.0/features/sheet_bead.json)

Bead

## Native reference text

## Bead

`sheet_bead` (mitcad#2645) presses stiffening ribs into a flat face of a
sheet-metal body along lines and arcs of a sketch on that face, with
`add_feature` and `edit_feature`, ordinary parameters, preview, Undo and
persistence. The geometry and its conventions are in
[docs/sheet-metal.md](../../../docs/sheet-metal.md#bead-mitcad2645).

```json
{"type":"sheet_bead","body":"F3.b0","sketch":"F4","curves":["c1","c4"],
 "profile":"trapezoid","width":10,"depth":3,"angle":"60 deg",
 "direction":"in","ends":"run_out","run_out":12,"radius":1.5}
```

| Field | Meaning |
|---|---|
| `body` | the sheet-metal body |
| `sketch` | a sketch on the front or back surface of one of its flat faces (the bead's face) |
| `curves` | the sketch's lines, arcs and circles: the centre lines. Those meeting end to end make one bead; separate chains are separate beads of the feature |
| `profile` | `round` (default: a circular arc across, at most half as deep as it is wide), `u` (flanks normal to the face, a bottom of radius `width / 2`), `v`, `trapezoid` (flanks at `angle`, a flat crown) |
| `width` | across the bead on its face, between the lips' virtual sharps |
| `depth` | from the face to the crown's virtual sharp |
| `direction` | `out` (default): the face stands out, a rib on its side; `in`: the face is pressed in, the rib on the other side |
| `ends` | `round` (default: the section turned half a turn about the end) or `run_out` (a straight ramp from the face up to the crown) |
| `run_out` | a run-out's length along the centre line between its virtual sharps (default: the width) |
| `angle` | a trapezoid's flank angle to the face (default 60 degrees) |
| `radius` | the inside radius of the bead's bends (default: the rules' bend radius) |

The sheet keeps its thickness: across the bead the other surface is the
face's curve offset by the thickness (each bend of the bead has the inside
radius `radius`, so the face has `radius + thickness` where it is the
outside). Along a line the section is swept straight, about an arc it
turns about the arc's centre, a corner between two lines turns it on the
corner's outer side, a round end turns half of it half a turn. The body
stays a sheet: the bead is kept in the sheet's state (`sheet_state`'s
`overlays`, `{"type":"bead","feature":…,"panel":{…},"side":"front",
"chains":[…],"section":{…}}`, the centre lines in the panel's chart) and
pressed again wherever the panel lies, so Unfold, Refold, a flange or a
rules edit keep it. The Flat Pattern keeps the blank flat and lists the
beads (`flat_pattern`'s `beads`: `feature`, `direction` `up` when the bead
stands out of the viewed side, `outline` and `centerlines` as lines and
arcs in flat coordinates); the DXF draws them on the layer `BEAD`.

**Face names:** element `k` of the bead (its lines and arcs in order, then
its corners and ends, from 1) sweeps the face's section curves as
`side(c<1000 k + j>)` and the other surface's as `side(c<1000 k + 500 +
j>)`, `j` from 1 at the first lip: a round bead's crown on its first line
is `F5:side(c1002)`, the surface under it `F5:side(c1502)`.

**Free edges, corners and Fold** (mitcad#2682): a bead may cross its
face's free edges, running off the outline or across a hole or cutout,
made before or after it: it is pressed only on the face's material (its
joined tool cut down to the face's outline swept through the sheet), so
the form ends square to the face there, and a later `sheet_cut` or hole
through a bead cuts through the form. Such a bead must change the sheet
as it changes its face alone (a plate of the face's outline); the Flat
Pattern draws its outline and centre lines only on the face's material.
Corners may join lines and arcs alike (the outline's inner side cut back
where the offsets cross). A `sheet_fold` whose line leaves a bead on its
moving side gives the bead to the moving panel (`panel` becomes the
fold's), so it folds with it.

**Refused, in words:** a sketch that is not on a flat face of the sheet
("a bead's sketch must lie on a flat face of the sheet"; curved faces and
the faces of a Lofted Flange are not supported); a centre line that
branches or doubles back, an arc tighter than half the bead's width,
lines or arcs at a corner too short for the width; sizes that make no
section (a round bead deeper than half its width, a trapezoid without a
crown, bends that do not fit); a run-out the line at its end cannot hold;
a bead within half its width of a bend of its face ("the bead reaches a
bend of its face": a bead across a bend is not supported), a free edge
running along the bead's lip within 0.01 mm without crossing it ("an edge
or hole of the face runs along the bead's lip"), centre lines entirely
off the face, beads that overlap ("beads overlap"), other material of the
sheet in the bead's way ("other material of the sheet lies in the bead's
way", also from a later change that puts it there), and a Fold whose bend
runs through a bead ("the fold's bend runs through a bead").

Code: `core/model/src/features/sheet_bead.rs` (the definition),
`core/model/src/sheet/bead.rs` (the section, the centre lines, the
outline), `core/model/src/sheet/folded/bead.rs` (the solid, the checks, the
rebuild), `app/commands/SheetCommands.cpp` (Bead). Tests: `core.model`
(`sheet/bead_tests.rs`: every profile's surfaces a thickness apart within
1e-9 mm, the chains, the outline, the refusals), `core.model.sheet`
(`sheet_bead_tests.rs`: the state, save and reopen, edits, the Flat
Pattern's beads and the DXF layer, the refusals, a bead off the edge and
a corner with an arc drawn on the face's material), `cli.sheet_bead` (a
straight, an arc and an L-shaped bead on a plate: volumes, the thickness
measured between crown and the surface under it, a rules edit, the Flat
Pattern, a flange that rebuilds the sheet, a cut through a bead, a bead
near the flange's bend refused; on a second plate a bead off the edge, a
corner between a line and an arc, a cut across a bead, and a Fold that
carries a bead, each a thickness thick) and the UI test
`tools/ui-scripts/sheet-bead.mitcad-ui`.
