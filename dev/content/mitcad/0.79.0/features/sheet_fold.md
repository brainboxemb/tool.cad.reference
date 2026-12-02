{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sheet_fold",
  "type": "reference",
  "url": "/mitcad/0.79.0/features/sheet_fold.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.79.0/features/sheet_fold.json)

Sheet process profiles \> A fold's own allowance

## Native reference text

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
