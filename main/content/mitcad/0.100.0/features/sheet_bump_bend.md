{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sheet_bump_bend",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/sheet_bump_bend.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/sheet_bump_bend.json)

Sheet process profiles \> sheet\_bump\_bend

## Native reference text

### sheet_bump_bend

Bump Bending makes a smooth turn on a press brake as a series of small
bends (hits), every bend line straight and parallel across the whole width
of one continuous sheet. The
designer gives the turn wanted; MitCad works out the number of hits, each
hit's angle, the bend lines' places and spacing, the flats between them
and the developed lengths. The target is one of two sources, kept as a
live reference (an edit of it rebuilds the hits):

- **An existing bend** (`body`, `bend`): the bend is replaced in its
  sheet. Its strip and seams go; the two walls beside it stay on their
  lines and run on to the first and the last hit; the hits and the flats
  between them are the feature's bends `0..n` and panels `1..n`. The bend
  must lie between two flat walls, be closed (not unfolded at that point),
  uninterrupted by holes across its lines, not a kerf bend and turn less
  than 180 degrees.
- **A sketched profile** (`rules`, `sketch`, `curves`, `width`, `side`,
  `reverse`, as a standalone [sheet_contour](#sheet_contour)'s): lines
  joined end to end, and between two of them a curve tangent to both: an
  arc, or another open curve that turns one way (an elliptical arc, a
  spline). The result is a new sheet body (`b0`) whose every such curve is
  a series of hits; a corner where two lines meet stays a single bend of
  the rules' radius.

```json
{"type":"sheet_bump_bend","body":"F3.b0","bend":{"feature":"F4","slot":0},
 "tooling_radius":2,"count":9}
{"type":"sheet_bump_bend","rules":"F1","sketch":"F6","curves":["c3","c6","c8"],
 "width":800,"tooling_radius":2,"max_angle":"10 deg"}
```

| Field | Meaning |
|---|---|
| `body`, `bend` | An existing bend's sheet body and the bend (`{feature, slot}`). |
| `rules`, `sketch`, `curves`, `width`, `side`, `reverse` | A profile's rules, sketch, curves (in the order the chain runs: the first runs away from the second), the sheet's extent along the sketch normal, the material's side (`right`, default; `left`; `center`) and the width against the normal. |
| `tooling_radius` | **Tooling Radius**: every hit's inside radius; none: the rules' bend radius. |
| `min_radius` | **Minimum Inside Radius**: the smallest the tooling makes; a Tooling Radius below it is refused. |
| `count` | Manual: the **Number of Bends** of each turn, a whole number from 1 to 1000; none: Automatic. |
| `max_angle` | Automatic: the **Maximum Angle per Bend**, above 0 and below 180 degrees. |
| `deviation` | **Maximum Deviation** of the formed inside profile from the target's, mm; none: 0.5. |
| `compare` | Keeps the target's and the formed inside sections as two polylines (the [feature_inputs](core.md#feature-inputs) query's `edges`), shown while the feature is selected or hovered on the timeline. Off by default. |

The target's inside radius `R`, total angle `A` and thickness come from
the source and the rules: the bend's radius and angle, or the profile's
curve, whose inside is the curve itself where the material lies away from
its centre, the curve less the thickness where the material lies on the
centre's side, less half the thickness for `center`. The flats are fitted
tangent to the target's inside, the two end walls kept on their lines,
and each corner where two flats meet is rounded at the Tooling Radius `r`.
A turn of `n` hits turns `A / n` at each, the sign kept. For a circular
target the flats are tangent at equal steps:

- the formed inside lies farthest from the target at the middle of each
  rounded corner, `(R - r) (sec(A / 2n) - 1)`;
- every flat between two hits is `2 (R - r) tan(A / 2n)` long on the
  inside, and each wall runs on `(R - r) tan(A / 2n)` past where the
  target's turn began;
- each hit's allowance follows from its angle, radius and the thickness by
  the rules' allowance method (with a K-factor `(A / n)(r + K t)`), so the
  developed pitch of the bend lines is a flat plus an allowance.

Along another curve the flats are tangent where the curve's tangent has
turned by those equal steps; the deviation is then measured between the
formed inside polyline and the curve's inside, both ways, and a turn takes
at most 200 hits.

**Automatic** (no `count`) takes the fewest hits that the Maximum Angle
per Bend allows whose deviation stays within the Maximum Deviation (up to
1000 hits). **Manual** takes the count and builds it even where it leaves
more than the deviation: a warning then says how far. Either way the
feature's information says what was made: `8 bends of 11.25° each, 19.3043
mm flats between them; the formed inside profile lies within 0.474 mm of
the desired one`. The reported case: a 90 degree turn of 100 mm inside
radius with a 2 mm tool leaves 0.620 mm with seven hits and 0.474 mm with
eight, so Automatic makes eight hits of 11.25°, nine with a 10° cap; nine
hits (Manual) at K 0.44 and 2 mm thickness have flats of 2 x 98 x tan 5° =
17.1478 mm, allowances of (π/18)(2 + 0.88) = 0.5027 mm and a developed
pitch of 17.6504 mm.

Each hit is an ordinary bend of the sheet: [Flat Pattern](#flat-pattern),
[Bend Order](#bend-order), the [bend table](#bend-table-export), a
drawing's bend notes and the [DXF export](#dxf-export) list every hit,
and the target's own bend is gone from the sheet.

Refused in words, the source left as it was: a Tooling Radius below the
Minimum Inside Radius or not smaller than the target's inside radius (the
flats would be shorter than the setbacks), flats or walls not longer than
their bends' setbacks (a curve tighter in places than the Tooling Radius),
no count of hits within the Maximum Deviation, a turn of 180 degrees or
more, a curve that is not tangent to its lines, turns back, or ends the
profile, two curves in a row, curves not joined as one chain, a closed
curve, a profile without a curve, and values out of range (checked when
the command is given).

Code: `core/model/src/features/sheet_bump.rs` (the definition),
`core/model/src/sheet/folded/bump.rs` (`plan_circular`, `facet`,
`chain_of`, `on_bend`, `on_profile`); a profile's sheet is built by
`contour::chain_sheet` with each hit's inside radius. Tests: the unit
tests `bump_tests.rs` (the count, angle and deviation of the reported
turn, the flats' places turning either way and on the outside, an
elliptical turn, the refusals) and `cli.sheet_bump_bend` (OCCT: the
reported sheet, its Flat
Pattern's blank and pitch, the bend table, a drawing's bend notes, the
DXF, edits, undo, suppression, comparison lines, refusals, profiles
turning either way and along an ellipse, saved and opened again).
