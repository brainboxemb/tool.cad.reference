{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "contour_roll_join",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/contour_roll_join.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/contour_roll_join.json)

Contour Roll joined to a sheet's edge

## Native reference text

## Contour Roll joined to a sheet's edge

```json
{"type": "sheet_contour_roll", "rules": "F1", "sketch": "F5", "curves": ["c6"],
 "axis": "c3", "angle": "90 deg", "body": "F3.b0"}
{"query": "contour_roll_join", "sketch": "F5", "curves": ["c6"]}
```

A `sheet_contour_roll` ([Contour Roll](#contour-roll-mitcad3126)) with
`body` joins that sheet body instead of making a new one: the sheet keeps
its identifier and becomes one body with the roll.

- **Profile.** `curves` is one sketch line along a free straight edge of a
  flat face of the sheet: on the edge's end face (its two ends within the
  thickness, at one depth) from one end of the edge to the other. Anything
  else is refused in words: `a contour roll joined to a sheet has a
  profile of one line, along the sheet's edge`, `the profile does not lie
  along a free straight edge of the sheet: …`, `the profile runs along
  part of the sheet's edge only: …`.
- **Rules.** `rules` must be the sheet's (`the sheet the contour roll
  joins is of another thickness than the roll's rules: …`, or `the contour
  roll's rules are not those of the sheet it joins: …`).
- **The join.** The roll leaves the edge along the sketch's normal
  (`reverse`: against it), as a roll of a new body does. Where that turns
  the face's outward direction (a sketch at an angle to the face), a bend
  of the rules' bend radius (`radius`: its inside radius) starts at the
  edge, the face keeping all its material (as Flange's position `edge`);
  the roll keeps the shape it is drawn with but is moved across the edge
  so that it starts on the bend's far tangent line. Where the roll runs on
  in the face's direction (a sketch at right angles to the face, turning
  away from it), there is no bend: the roll starts on the edge itself, a
  plain seam. The roll's material must carry on the face's (its front the
  face's front): else `the roll does not carry on the sheet's material
  from its edge: its material lies on the other side of the profile; flip
  the roll's side, or reverse it`. A full turn is refused (`a contour roll
  joined to a sheet turns less than a full turn: …`), as is a roll that
  runs into the sheet (`the roll runs into the sheet it joins: …`).
- **The sheet.** The state gains the bend (`<feature>` slot 0, a cylinder
  chart, its tangent lines seamed to the edge and to the roll) and the
  roll's rolled chart (panel `<feature>` slot 0, as a new body's), its
  start `g53` seamed to the bend or to the edge. The body is the sheet
  with the bend, built by the sheet construction, joined with the revolved
  roll.
- **Flat Pattern.** Laid flat from a flat face of the sheet (the default
  fixed face, the sheet's first): the bends developed as for any sheet,
  the roll's blank (its length along the roll at the unroll method's
  neutral radius, its width the profile's) laid in the plane where the
  roll starts, so the blank is one piece: for a plate with a roll joined
  by a bend, the plate's length, the bend's allowance and the roll's
  developed length. The bend is a bend line of the pattern; the DXF is
  written as for any sheet. The roll's panel as the fixed face is refused
  (`a curved panel is developed only as a sheet of its own`).
- **Later features.** As for a roll of its own: other sheet metal
  features refuse the joined sheet in words; it is changed by editing the
  roll.

The `contour_roll_join` query answers which sheet body a roll with this
profile (`sketch`, `curves`) would join: `{"body": "F3.b0"}`, or
`{"body": null}` when the profile is not one line or lies along no free
straight edge of a valid sheet as above (a sheet of a contour roll or a
lofted flange is not offered). The Contour Roll panel asks it when the
profile is picked.

Code: `core/model/src/features/sheet_contour_roll.rs` (`body`),
`core/model/src/sheet/folded/roll.rs` (the edge, the placement, the body,
`develop_joined` for the Flat Pattern), `bends.rs` (`add_roll_join`),
`document/flat_patterns.rs` (the query). Tests: `roll_tests.rs` (the edge
found along all of it, part of it refused, off the end face refused; the
roll's place after a bend of 90 degrees, with its own radius, on tangent
without a bend, the material on the wrong side refused),
`sheet_contour_roll.rs` (two curves and a full turn refused when joined),
`tools/cli/tests/sheet_contour_roll_join.json` and its `_reopen` pass
(ctests `cli.sheet_contour_roll_join`, `cli.sheet_contour_roll_join_reopen`,
OCCT: a 100 x 40 x 2 plate and a quarter roll of radius 30 drawn on its
edge in the plate's plane, joined by a bend of 90 degrees: one body of
8000 + 1320 pi, its box; one blank 100 + 2 pi + 14.5 pi long; the query;
the angle and the axis edited; the refusals; the same profile as a new
body; reopened).
