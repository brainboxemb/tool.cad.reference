{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "material_units",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/material_units.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/material_units.json)

Material properties

## Native reference text

Material properties

| Query | Fields | Result |
|---|---|---|
| `material_units` | `units` (`metric` or `imperial`: the design's when left out), `temperature` (`C` or `F`, the preferred unit when left out) | `units`, `temperature`, `quantities` (`density`, `stress`, `temperature`, `expansion`, `ratio`: each `{symbol, scale, offset}`, a value in the model's unit shown as `value * scale + offset`: psi's scale is 145.0377), `properties` (`{key, name, group, group_title, quantity, unit}` in their order), `printing` (the print settings' `temperature` and `bed_temperature`: `{key, name, quantity, unit}`) |
