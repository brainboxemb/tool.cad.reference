{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "sheet_flange",
  "type": "reference",
  "url": "/mitcad/0.83.0/features/sheet_flange.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.83.0/features/sheet_flange.json)

Lofted Flange \> Lofted Flange: Sheet Cut, notches, Flange and Hem

## Native reference text

### Lofted Flange: Sheet Cut, notches, Flange and Hem

```json
{"type":"sheet_cut","body":"F5.b0","stationary":{"feature":"F5","slot":0},
 "profiles":[{"sketch":"F7","region":"r{…}"}]}
{"type":"sheet_cut","body":"F5.b0","mode":"straight","extent":{"type":"through_all"},
 "profiles":[{"sketch":"F12","region":"r{c1}"}]}
{"type":"sheet_flange","body":"F5.b0",
 "boundary":{"panel":{"feature":"F5","slot":0},"curve":{"type":"generated","feature":"F5","slot":1400001}},
 "angle":1.5707963267948966,"length":{"mode":"tangent","value":15},"position":"edge"}
```

- **Notches.** A cut by an ordinary feature or by Sheet Cut whose walls
  reach the sheet's edge changes the chart's outline: each chain of the
  walls' front edges from edge to edge takes the material on the side the
  result has none, closed along the chart's boundary on that side (from
  chain to chain where several cuts close one notch). Edges already on the
  chart's boundary are earlier cuts' and are left as they are. Refused in
  words: a cut whose edge neither closes nor reaches the sheet's edge,
  cuts that reach the edge and cross each other ("…make them one cut"), a
  cut that parts the sheet in pieces ("…its sheet stays one piece").
- **Sheet Cut** on a lofted flange's sheet: the lofted flange is the fixed
  panel (`stationary` it, or left out with `straight`); `open_bends` must
  be empty. Developed: each sketch lies on the front or the back of a flat
  facet ("the cut's sketch does not lie on the front or the back of a flat
  facet of the lofted flange" otherwise), its profiles are cut through the
  thickness at right angles to that facet. Straight: the profiles swept
  along the sketch's normal, as on any sheet. Either way the sheet follows
  the result as for an ordinary feature's cut (holes, cut-outs, notches,
  walls at right angles through the sheet); a cut it does not take is
  refused in words, never kept as an overlay. A cut across a fold onto the
  next facet has slanted walls there and is refused.
- **Flange and Hem** (`sheet_flange`, with or without `hem`) on a straight
  edge of the lofted chart (`boundary` a curve `g<1400000+>` of the lofted
  flange, a piece of the edge after cuts) that lies on one flat facet: the
  chart is laid in the facet's plane and the flange made as on a planar
  panel; its setback and reliefs must stay on that facet (cut through the
  thickness at right angles to it), so on a facet that narrows away from
  the edge use `position: edge` or offsets. The bends and walls are built on
  a strip of the facet along the edge, and what the body does not hold of
  them (with the wedge where the transition's wall along the profile
  slants off the square of the edge) is joined to it; the Flat Pattern (the lofted flange the
  fixed panel) lays each flange flat beside its facet, its `bends` entries
  with their allowance. Refused in words: an edge that is curved or not on
  one flat facet, a flange on several edges or a run of edges, a half open
  corner, a flange on the lofted flange's flanges, a setback or relief
  that reaches past the folds beside the edge, a bend or wall that runs
  into the transition, a fixed panel other than the lofted flange in the
  Flat Pattern. Other sheet metal features (Bend, Fold, Unfold, corners)
  on the sheet are still refused ("a lofted flange's sheet takes Sheet
  Cut, and Flange and Hem on a straight edge of a flat facet; …").

Code: `sheet/folded/lofted_cut.rs` (notches, Sheet Cut) and
`lofted_flange.rs`; `lofted::developed` lays the flanges flat. Tests:
`lofted_cut_tests.rs`, `lofted_flange_tests.rs` and
`cli.sheet_lofted_flange_sheet_features` (a press brake rectangle to a
circle: a developed Sheet Cut, a notch at the rectangle's edge and a
straight Sheet Cut against the facets less the cut-outs; a Flange on a
facet's edge against that plus its wall and bend's arc; an open Hem; a
cut on no facet refused).
