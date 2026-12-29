{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "shaft_groove_sizes",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/shaft_groove_sizes.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/shaft_groove_sizes.json)

Shaft grooves \> shaft\_groove\_sizes

## Upstream example (not replay-verified)

```json
{
  "face": {
    "body": "F2.b0",
    "face": "F2:side0"
  },
  "kind": "retaining_ring",
  "query": "shaft_groove_sizes"
}
```

## Native reference text

Shaft grooves > shaft_groove_sizes

| Query | Fields | Result |
|---|---|---|
| `shaft_groove_sizes` | `face` (`{"body", "face"}`, a shaft's side or a bore's wall) and optionally its `component` (the active one without it); or `diameter` (mm) and `hole` (a bore's; default false). Optional `kind` and `standard`: only those | what the standards have for it: `diameter`, `hole`, `length` (the face's; null for a `diameter`), `standards` and `fits` (the width's tolerance class of each `fit`) |

# Holes, threads and machine elements

Each feature type, command and query of this topic has one entry here:

- queries: `shaft_groove_sizes` ([Shaft grooves](#shaft-grooves)),
  `hole_sizes` ([Clearance holes and recesses by screw
  size](#clearance-holes-and-recesses-by-screw-size)), `thread_undercut`
  ([Thread undercuts from public tables](#thread-undercuts-from-public-tables)),
  `gear_values` and `gear_link` ([gear](#gear)), `pulley_values`
  ([pulley](#pulley)), `seat_frame` ([Seats on shafts](#seats-on-shafts)),
  `place_frame` ([The `at` placement](#the-at-placement)), `gear_pair`
  ([Gear Pair](#gear-pair)), `belt_drive` and `belt_check` ([Belt
  Drive](#belt-drive)), `gear_drive` and `gear_drive_values` ([Gear
  Drive](#gear-drive)), `cam_thread_standard` and `cam_turn_face` ([Turn
  Threading from the thread table and the picked
  face](#turn-threading-from-the-thread-table-and-the-picked-face));
