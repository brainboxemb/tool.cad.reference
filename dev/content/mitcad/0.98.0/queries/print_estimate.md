{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "print_estimate",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/print_estimate.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/print_estimate.json)

Print analysis

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F2.b0"
  ],
  "query": "print_estimate"
}
```

## Native reference text

Print analysis

| Query | Fields | Result |
|---|---|---|
| `print_estimate` | `bodies`, the `estimate` fields (`enabled` taken and ignored) | `volume`, `area` (mm³, mm²), `shell_volume`, `infill_volume`, `filament_volume` (mm³), `mass` (g), `length` (m of filament), `cost` (or `null` without a price), `material` (its name; the names of several, comma-separated), `material_id` (`null` for several), `density` (g/cm³; of several, the filament's mean), and `bodies`: the same per body with `body` and `name` |

## Infill Zones: infill_zones

**Which zones count.** The body's last Infill Zones feature that is built,
not suppressed and before the timeline marker. Outside its zones the
body's own `fill_density` stays. The zones go with the body and its plate;
they stay where they were made when a later feature changes the body.
`print_settings` of the body gives them as `infill_zones`
(`{feature, name, zones: [{density, share}], mean}`), and `print_estimate`
counts them and gives the same per body.

### Materials > What a body is made of

- **The material:** its own material, else the default material of the
  nearest component up the occurrence path that places it (its own
  component first), else the root's, else steel. Without a path (a body's
  mass in `properties`, `print_estimate`, the computed `Material`
  property) the body's own component and the root count.

## Simulation studies: print strength

The `simulation_print` query gives each value as `{value, from, body}`,
`from` `study`, `body`, `orientation`, `default` or `missing`, `body` the
value without the study's own; also `shear_strength_z`, the `materials`,
what is `missing` in words and the print's `estimate` with these values
(`mass` g, `filament_length` m, `filament_volume` and `volume` mm³, as
`print_estimate`'s, and `print_time` s). The print time is the extrusion's:
one wall loop at `external_perimeter_speed`, the others at
`perimeter_speed`, the infill at `infill_speed` (at 100 % at
`solid_infill_speed`), each held down by `filament_max_volumetric_speed`;
travel, acceleration, cooling, supports and heating are not in it, so a
print takes longer. It is null while a speed it needs is not given:

```json
{"query": "simulation_print", "study": "PrintStrength1"}
→ {"study": "PrintStrength1",
   "values": {"layer_height": {"value": 0.2, "from": "body", "body": 0.2}, …,
              "build_direction": {"value": [0, 0, 1], "from": "default", "body": [0, 0, 1]}},
   "shear_strength_z": {"value": 17.64, "from": "material", "body": 17.64},
   "materials": [{"id": "3dprinting/petg/default", "name": "PETG"}],
   "missing": [], "estimate": {"mass": 12.4, "filament_length": 4.1, "print_time": 2650, …}}
```
