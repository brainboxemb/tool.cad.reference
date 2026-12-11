{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "material_units",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/material_units.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/material_units.json)

Material properties

## Native reference text

Material properties

| Query | Fields | Result |
|---|---|---|
| `material_units` | `units` (`metric` or `imperial`: the design's when left out), `temperature` (`C` or `F`, the preferred unit when left out) | `units`, `temperature`, `quantities` (`density`, `stress`, `temperature`, `expansion`, `ratio`: each `{symbol, scale, offset}`, a value in the model's unit shown as `value * scale + offset`: psi's scale is 145.0377), `properties` (`{key, name, group, group_title, quantity, unit}` in their order), `curves` (mitcad#3353: the stress–strain curve, `{key, name, group, group_title, strain_name, stress_name, strain_quantity, stress_quantity, unit, max_points}`, `unit` its stresses'), `printing` (the print settings' `temperature` and `bed_temperature`: `{key, name, quantity, unit}`) |
