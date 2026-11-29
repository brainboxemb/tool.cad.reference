{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "sheet_bodies",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/sheet_bodies.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/sheet_bodies.json)

Sheet-metal command UI and Flat Pattern DXF \> DXF export

## Native reference text

### DXF export

```json
{"cmd":"export_flat_pattern_dxf","body":"F3.b0","path":"flat.dxf",
 "units":"mm","version":"r2000","tangents":false,"reference_side":"front"}
```

Writes the body's (uid or name) Flat Pattern to a `.dxf` file: the item's
settings, or those a new item would get when the body has none (its lowest
panel, the panel's x axis, the front); `reference_side` views the other side
for this file only. Only a valid pattern is written; an invalid, blocked or
unavailable one fails with its reasons and writes nothing. The refusal a
person reads names the body as the browser does, or says "this body" or
"this sheet" when it has no name at the marker, never by its uid
(mitcad#1639, the rule of mitcad#1327): `the Flat Pattern of Bracket is
invalid: this body is no longer sheet metal: Scale1 changed it …`; its
detail for agents (the text after the error's `[placed: …]` line) has the
body's uid, the reasons with their ids and each cause as `[F5: …]`. The
Flat Pattern's own refusals (`set_flat_pattern`, `remove_flat_pattern`) do
the same (`Bracket has no Flat Pattern`, `the chosen fixed panel is not a
panel of Bracket`). The drawing is made
from the evaluated outline and bend lines, never from the solid: each cut
contour once (no front/back duplicates), with consecutive pieces of one line or
circle that chart seams split joined again (a straight edge across a bend is
one `LINE`, a hole one `CIRCLE`); exact arcs, ellipses and splines are kept.

| Layer | Entities | Colour |
|---|---|---|
| `CUT_OUTER` | the exterior contour | 7 |
| `CUT_INNER` | holes and other inner contours | 6 |
| `BEND_UP` | centre lines (`u = BA/2`) of bends whose inside is on the viewed side | 3 |
| `BEND_DOWN` | centre lines of the other bends | 1 |
| `BEND_TANGENT` | with `tangents`: lines at `u = 0` and `u = BA` | 8 |

All four (five) layers are declared even when empty. Coordinates are the
pattern's frame (the fixed panel's material axes on the viewed side; `back`
mirrors `x`), so the drawing stays put when the body is edited, and are
written in `units` (the design's length unit when left out, mitcad#1408;
`mm`, `cm`, `m`, `in`, `ft` and the other units `set_units` reads; `unit` is
its older name) with `$INSUNITS` and `$MEASUREMENT` set
([DXF units](#the-length-unit-of-dxf-exports-mitcad1408)).
`version` is `r2000` (default) or `r12`. The answer has `path`, `body`, `unit`
and `units` (both the unit written), `stationary`, `reference_side`, `entities`, `layers` (`name`, `entities`),
`bends` (`up`, `down`) and `bounds` (in the unit). `mitcad-cli export-flat`
runs it; MCP's `model_export` takes `format: "dxf"` with `flat_pattern` (the
body) instead of `sketch`. The `sheet_reference`, `sheet_seam` and
`sheet_bodies` queries are MCP read-only queries, and the sheet feature types
and `set_flat_pattern`/`remove_flat_pattern` are MCP model commands.


### Sheet process profiles > Commands by profile

`sheet_bodies` adds `allowance` (the method's type), `process` and `kerf`
to each body; `k_factor` is null for another method than a K-factor.
