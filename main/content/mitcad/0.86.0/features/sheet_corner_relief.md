{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sheet_corner_relief",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/sheet_corner_relief.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/sheet_corner_relief.json)

Sheet Unfold, Refold and Flat Pattern \> Corner relief

## Native reference text

### Corner relief

```json
{"type":"sheet_corner_relief","body":"F3.b0",
 "bends":[{"feature":"F4","slot":0},{"feature":"F5","slot":0}],
 "relief":{"type":"round","width":6,"depth":2}}
```

`sheet_corner_relief` (mitcad#209) relieves the junction of two bends. The
junction is found with a panel held and the bends developed into its plane:
the panel both bends leave (`panel` selects it when they share several). Bends
that leave no common panel (mitcad#125: their panels meet through planar seams,
other panels or bends) are developed together with every bend on the seam path
between them, holding the panel next to the first bend on the shortest such
path, or `panel`, which must then join one of the two bends ("joins neither"
otherwise). `s` measures distance from the tangent line through which the
development reaches a bend (the one on the common panel) into its strip; the
`s = 0` lines meet at the junction `J0` and the centrelines (`s = BA/2`) at `C`,
which does not depend on that choice. The relief is cut from all material in
the panel's developed plane exactly as `sheet_cut` does, then the input
configuration returns. `relief` overrides the rules' `corner_relief`:

| `type` | Removed region |
|---|---|
| `round` | disc of diameter `width` centred at `C` |
| `rectangular` | the crossing of two bands of width `width` centred on the two centrelines: for perpendicular bends the square of side `width` centred at `C` with sides along both bends' developed directions, otherwise the parallelogram with sides parallel to both bend lines and `width` across each strip (area `width^2 / sin(angle)`; mitcad#125) |
| `tear` | exactly the crossing zone `0 <= s1 <= BA1`, `0 <= s2 <= BA2`, the minimum separation of the two bend zones; no size |

`depth` is used by bend reliefs only. Relief curves are generated curves of the
feature (`F<relief>/g<k>`) and keep that provenance through later cuts,
Unfold and Refold. Parallel bends (no junction), bends not connected through
registered seams, a relief that removes a whole panel or strip (the flange is
too short for it) or disconnects the sheet, and one reaching a seam of a
third, folded bend fail. A relief that removes nothing gives a warning.
