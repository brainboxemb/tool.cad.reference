{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "filament_change_preview",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/filament_change_preview.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/filament_change_preview.json)

Filament changes at print heights

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F2.b0"
  ],
  "query": "filament_change_preview"
}
```

## Native reference text

Filament changes at print heights

| Query | Fields | Result |
|---|---|---|
| `filament_change_preview` | `bodies` (uids; when left out every shown printed body, a [reference wing](solid-features.md#wing-structure-ribs-and-spars-made-to-a-wing) only when a plate has it) | What Send to Slicer draws over the view while its Filament changes section is open: `bands` (`[{color: "#RRGGBB", triangles: [x, y, z, …]}]`, nine numbers per triangle, design mm: each shown placement cut at its plate's layer boundaries in the colours it prints with, as `print_colors`), `rings` (six numbers per segment: where each change's boundary crosses the placement), `notes` (events left out) |
