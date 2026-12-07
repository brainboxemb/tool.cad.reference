{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "filament_change_preview",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/filament_change_preview.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/filament_change_preview.json)

Filament changes at print heights \> Filament changes at planes and faces

## Native reference text

Filament changes at print heights > Filament changes at planes and faces

| Query | Fields | Result |
|---|---|---|
| `filament_change_preview` | `bodies` (uids; every shown printed body when left out) | What Send to Slicer draws over the view while its Filament changes section is open: `bands` (`[{color: "#RRGGBB", triangles: [x, y, z, …]}]`, nine numbers per triangle, design mm: each shown placement cut at its plate's layer boundaries in the colours it prints with, as `print_colors`), `rings` (six numbers per segment: where each change's boundary crosses the placement), `notes` (events left out) |
