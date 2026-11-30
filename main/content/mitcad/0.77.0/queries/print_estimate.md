{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "print_estimate",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/print_estimate.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/print_estimate.json)

Print analysis

## Native reference text

Print analysis

| Query | Fields | Result |
|---|---|---|
| `print_estimate` | `bodies`, the `estimate` fields (`enabled` taken and ignored) | `volume`, `area` (mm³, mm²), `shell_volume`, `infill_volume`, `filament_volume` (mm³), `mass` (g), `length` (m of filament), `cost` (or `null` without a price), `material` (its name; the names of several, comma-separated), `material_id` (`null` for several), `density` (g/cm³; of several, the filament's mean), and `bodies`: the same per body with `body` and `name` |

## Materials

- **What a body is made of:** its own material, else the default material
  of the nearest component up the occurrence path that places it (its
  own component first), else the root's, else steel. Without a path (a
  body's mass in `properties`, `print_estimate`, the computed `Material`
  property) the body's own component and the root count. That last
  steel is no body's material (mitcad#1817): Physical Properties
  (`properties`), the computed properties, the Center of Mass marker, the
  parts list's and drawing tables' material columns and a drawing's title
  block (MATERIAL, MASS) say a body without a material has none (`No
  material`, or nothing) and give it no mass, nor its component or the total while
  it has such a body; the marker leaves it out and says how many it left
  out. Only print analysis gives such a body the print default (below).
