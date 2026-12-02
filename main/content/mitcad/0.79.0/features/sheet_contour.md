{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sheet_contour",
  "type": "reference",
  "url": "/mitcad/0.79.0/features/sheet_contour.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.79.0/features/sheet_contour.json)

Contour Flange, Convert to Sheet Metal and Perforate \> Contour Flange

## Native reference text

### Contour Flange

```json
{"type":"sheet_contour","rules":"F1","sketch":"F2","curves":["c1","c4","c6"],
 "width":50,"side":"right","reverse":false,"radius":3}
```

`curves` are sketch lines joined end to end, in the order the chain runs
(the first line runs away from the second; one line runs from its start).
The chain is the sheet's surface on the rules' reference side, the material
on `side` of it (`right`, the default, or `left` of travel, seen from the
sketch's front), `width` along the sketch's normal (against it with
`reverse`). Every corner is the virtual sharp of a bend of `radius`
(default: the rules'). The new body is `<feature>.b0`; panel `i` is the
straight part of line `i` (slot `i`, its curves `g<50+100i>` to
`g<53+100i>`, `51` at its far end), bend `i` (slot `i`) joins panels `i`
and `i+1`. Refused: curves that are not lines or do not join, lines in one
line, and a line not longer than the setbacks of its bends.
