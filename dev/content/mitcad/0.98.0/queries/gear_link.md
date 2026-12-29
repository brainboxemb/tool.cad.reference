{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "gear_link",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/gear_link.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/gear_link.json)

Gears \> gear

## Upstream example (not replay-verified)

```json
{
  "gear": "F5",
  "query": "gear_link"
}
```

## Native reference text

Gears > gear

| Query | Fields | Result |
|---|---|---|
| `gear_link` | `gear` | `command`: the `add_motion_link` `link_gears` would run, or `reason` why it cannot |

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
