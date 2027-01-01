{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sheet_corner_seam",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/sheet_corner_seam.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/sheet_corner_seam.json)

Feature definitions \> sheet\_corner\_seam

## Native reference text

### sheet_corner_seam

Corner Seam joins two flat walls of a sheet that meet, or nearly meet, at a
corner. It works on any existing sheet, made by the Sheet Parts commands or
by Convert to Sheet Metal, and edits the flat faces' material (their
charts), as Sheet Cut to a plane does: the walls are cut square to their
surfaces, the body stays one sheet, and the Flat Pattern, Unfold and later
features see the changed outlines
([docs/sheet-metal.md](../../../../docs/sheet-metal.md#corner-seam-and-rip-mitcad3123)).

```json
{"type": "sheet_corner_seam", "body": "F3.b0",
 "edges": [{"panel": {"feature": "F4", "slot": 0}, "curve": {"type": "generated", "feature": "F4", "slot": 52}},
           {"panel": {"feature": "F7", "slot": 0}, "curve": {"type": "generated", "feature": "F7", "slot": 50}}],
 "seam": "overlap", "gap": 0.5, "extend": true}
```

- `edges` names one straight boundary of each wall (the boundary form a
  Flange takes, from `sheet_reference`): the ends of the two walls that
  face each other, the first wall first. The corner's line is where the
  planes of the walls' outside surfaces (each wall's surface away from the
  other wall) meet.
- `seam` (default `symmetric`): `symmetric`, neither wall runs over the
  other and each ends the gap short of the other wall's inside surface;
  `overlap`, the first wall runs on over the second's end to its outside
  surface and the second ends the gap short of the first's inside surface;
  `reverse_overlap`, the second runs over the first; `miter`, both end on
  the plane bisecting the corner (45 degrees at a right angle), half the
  gap off it each way, as Flange's Bisect mitre.
- `gap` (mm, not negative; default the sheet's thickness). An overlap needs
  a gap above 0 (walls that touch over a face make no sound solid).
- `extend` (default false, Extend Corner): each wall first runs on, its
  picked end swept towards the corner's line square to it in the wall's
  plane, past the seam, and is then cut back to it. Without it a wall that
  ends short of the seam is left as it is, with the warning `a wall ends
  short of the seam, so the corner is wider than the gap; turn on Extend
  Corner …`. On a sloped wall (a flange wall's end against a contour
  flange's sloped end) the corner's line runs along the slope, so Extend
  Corner adds a four-sided piece whose sides leave the end's corners square
  to that line, and the other wall's end stays the gap short of the wall.
- The corner gap is recorded in the sheet's state (`gaps` of `sheet_state`,
  as a rip of Convert to Sheet Metal), so a later flange on several edges
  mitres its walls across it and the Flat Pattern holds it.

**Over bends.** A seam whose cut reaches a wall's bend (the seam between the
wall and the bend, e.g. a Symmetric gap or an Overlap gap wider than the
walls' clearance at the corner, or flanges whose bends run on to the
corner) trims the bend with the wall: the bend is developed into the
wall's plane, as a Sheet Cut across bends does, and the wall's cut line
runs on straight across it to its far tangent line, so the face the bend
leaves keeps all its material and the seam between that face and the bend
ends where the bend ends (the rest of the face's edge becomes a free edge).
Where a trimmed bend meets a bend of the other wall at a corner of the face
they both leave, the rules' corner relief is cut there, as a flange cuts it
at its corners ([sheet_corner_relief](#sheet_corner_relief): only when the
rules relieve flange corners, neither bend's feature has a relief of its
own, and the relief is Rectangular or Round). Two Flanges' bends keep the
relief the later Flange cut where its bend met the earlier one: it lies at
the same place, which the trim does not move. The Flat Pattern holds the
trimmed bends. The corner relief at the walls' bends otherwise stays as
their flanges cut it by the rules.

**Refused in words**, the walls painted: both edges on one wall (when the
feature is added), a wall that is not flat or an end that is not straight,
parallel walls, an edge that is not the end of its wall facing the other
wall, walls that run side by side for an overlap or a symmetric seam, a
seam that would remove a wall whole, a seam that would cut across where a
wall joins a flat face beside it in its plane, one through a bend that is
not round, one that would remove a wall's whole bend (`make the gap
smaller`), and a corner relief that does not fit.

The panels: [app/COMMANDS.md](../../../../app/COMMANDS-3.md#corner-seam-and-rip-mitcad3123),
[over bends](../../../../app/COMMANDS-3.md#corner-seam-over-bends-and-rip-at-a-picked-point-mitcad3378).

Code: `core/model/src/features/sheet_seam.rs` (definitions),
`core/model/src/sheet/folded/seam.rs` (`corner_seam`, `across_bends`: the
bend trim and the corner relief). Tests:
`core/model/src/sheet/folded/seam_tests.rs` (the corner of two walls and
where each seam type ends them, the sweep, the cut clipped at a bend's far
tangent line), `core/model-tests/sheet/src/sheet_seam_tests.rs` (mock
kernel: inputs, refusals, round trip), `cli.sheet_corner_seam`
(`tools/cli/tests/sheet_corner_seam.json`; an Overlap whose second wall's
cut trims its bend, the volume and the Flat Pattern),
`cli.sheet_corner_seam_bend_relief` and `cli.sheet_corner_seam_contour_relief`
(the same corner with bends made by Bends with tangent ports, and by
Contour Flanges of one line, the later of which cuts the relief itself;
each also with either bend's feature given a relief of its own, which
keeps the corner), `cli.sheet_corner_seam_sloped_wall` (a flange wall's
end against a 30-degree contour flange's end, Overlap 2 with Extend
Corner: 451.48 mm³ gained, the moved end 14 x 2 on the contour flange's
outside surface, the gap recorded, the Flat Pattern valid).
