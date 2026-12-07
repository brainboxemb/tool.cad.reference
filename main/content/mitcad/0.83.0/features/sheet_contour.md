{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "sheet_contour",
  "type": "reference",
  "url": "/mitcad/0.83.0/features/sheet_contour.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.83.0/features/sheet_contour.json)

Contour Flange's options

## Native reference text

## Contour Flange's options

The standalone contour flange (`sheet_contour`,
[Contour Flange](commands-2.md#contour-flange)) takes these fields beside
its `width`, `side`, `reverse` and `radius`:

```json
{"type":"sheet_contour","rules":"F1","sketch":"F2","curves":["c1","c4","c6","c9"],
 "width":30,"width2":10,"side":"center","new_component":true}
```

- `side`: `right` (the default), `left` or `center`: the lines are the
  sheet's middle, half the thickness on each side. The sheet is built from
  the lines moved half the thickness to the left of travel (each line moved
  square to itself, the corners where the moved lines meet) with the
  material on their right, so its bends, setbacks and Flat Pattern are
  those of that surface. Refused when a line is too short for its moved
  corners or two lines turn back onto each other.
- `width2` (Two Sides): the sheet also runs that far on the other side of
  the sketch plane, against `width`'s way (`reverse` turns both); 0 or
  more.
- `symmetric` (Symmetric): `width` is the whole width, split evenly about
  the sketch plane. Not with `width2`.
- Several chains: `curves` are lines joined end to end in the order they
  run; a line touching none of the chain before it starts a further chain.
  Each chain is a sheet body of its own: chain `k` (from 0) is
  `<feature>.b<k>`, its panels and bends in the slots from `1000k` (panel
  `i` of chain `k` is slot `1000k + i`, its curves `g<50+100s>` to
  `g<53+100s>` for its slot `s`). Refused: a line that touches the chain
  before it elsewhere than at its end, chains that meet, more than 1000
  chains or a chain of more than 999 lines.
- `new_component`: the sheet bodies go into a new component placed in the
  feature's own, as an Extrude's New Component; the rules and the sketch
  stay where they are. The bodies' sheet states go with them (their
  owner is the new component) and keep naming the rules, which a sheet
  feature reads wherever they are: a Flange, a Hem or another sheet
  feature on such a body is added in the new component (`add_feature`'s
  `component`; the app's Flange and Hem activate it on the pick), as any feature on that
  component's bodies; added in the feature's own component it fails, the
  body not being one of that component's (mitcad#3430).
- `radius` is the bends' radius for this feature only; the rules keep
  theirs.

A definition without these fields is the sheet it was: the material on the
right, one way, one chain, in the feature's component. A contour roll
(`sheet_contour_roll`) takes `side` `right` or `left` only; `center` is
refused there.

The Contour Flange command offers them without an edge (app/COMMANDS.md,
"Contour Flange's options"). Tests: the mock model's
`core/model-tests/sheet/src/sheet_contour_options_tests.rs` (bounds of a
centred wall, Two Sides, Symmetric and reversed widths, two chains and the
second's slots, New Component, the refusals, a Flange and a Hem in the
new component, mitcad#3430) and the CLI's `cli.sheet_contour_options`
with its reopen pass (OCCT volumes, boxes and Flat Pattern areas of each
option on a two-line L; mitcad#3430: a Flange at the second panel's free
end and an open Hem at the first panel's start added in the new
component, `1000 + 200 pi` mm3 and `500 + 90 pi` or `500 + 80 pi` mm2 of
Flat Pattern each).
