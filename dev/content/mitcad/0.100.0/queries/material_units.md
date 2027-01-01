{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "material_units",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/material_units.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/material_units.json)

Material properties

## Upstream example (not replay-verified)

```json
{
  "query": "material_units",
  "temperature": "F",
  "units": "imperial"
}
```

## Native reference text

Material properties

| Query | Fields | Result |
|---|---|---|
| `material_units` | `units` (`metric` or `imperial`: the design's when left out), `temperature` (`C` or `F`, the preferred unit when left out) | `units`, `temperature`, `quantities` (`density`, `stress`, `temperature`, `expansion`, `conductivity`, `strain` (the elongation, %), `specific_heat`, `ratio`: each `{symbol, scale, offset}`, a value in the model's unit shown as `value * scale + offset`: psi's scale is 145.0377), `properties` (`{key, name, group, group_title, quantity, unit}` in their order), `curves` (the stress–strain curve and the S-N curve, whose `strain_name` is Cycles, each `{key, name, group, group_title, strain_name, stress_name, strain_quantity, stress_quantity, unit, max_points}`, `unit` its stresses'), `printing` (the print settings' `temperature` and `bed_temperature`: `{key, name, quantity, unit}`) |
