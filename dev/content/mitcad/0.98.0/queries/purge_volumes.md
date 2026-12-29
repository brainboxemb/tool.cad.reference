{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "purge_volumes",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/purge_volumes.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/purge_volumes.json)

Purge volumes

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F2.b0",
    "F5.b0"
  ],
  "query": "purge_volumes"
}
```

## Native reference text

Purge volumes

| Query | Fields | Result |
|---|---|---|
| `purge_volumes` | `bodies` (uids of the bodies printed, in order; the design's but a [reference wing](solid-features.md#wing-structure-ribs-and-spars-made-to-a-wing) when left out) | `multiplier`; `slots`: `{material, name, color, appearance, purge_into, purge_out, bodies}` (the export's slots, above; the values used: the material's own or its colour's); `volumes[from][to]`: `{computed, volume, edited}` (`volume` the one used, `edited` set by hand) |

## A filament's colour is its appearance

- **What prints.** The appearance a body prints with is its own, else
  that of the component whose default material it is made of, else the
  material's default; `print_settings`' `filament` gives it as
  `appearance`, and its colour is the filament's `filament_colour`.
  The [export](#export-to-a-slicer) makes a filament slot per material and
  appearance in the order of first use: two bodies of one material in two
  colours are two slots with the same values (the material's and its
  variant's) and different colours, as the slicer's colour map and an
  automatic material system take them. The `purge_volumes` query makes
  the same slots ([Purge volumes](#purge-volumes)). The warning for more
  filaments than the printer has slots counts these slots.
