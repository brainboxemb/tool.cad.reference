{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "thread_undercut",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/thread_undercut.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/thread_undercut.json)

Feature definitions \> thread \> Thread undercuts from public tables

## Upstream example (not replay-verified)

```json
{
  "designation": "M10x1.5",
  "query": "thread_undercut"
}
```

## Native reference text

Feature definitions > thread > Thread undercuts from public tables

| Query | Fields | Result |
|---|---|---|
| `thread_undercut` | `designation`, `standard` (`iso_metric` when left out), `internal` (false when left out), `form` (`normal` when left out); for `custom` `major` and `pitch` instead of `designation`, and its `basis` (ISO metric when left out) | the size's undercut from the tables: `width`, `diameter`, `radius`, `clear_width` (g1 min, mm) and `angle` (30, degrees to the axis); refused for a pitch or form the tables have no row for |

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

#### Feature definitions > thread > Custom threads with a basis, a designation and a class

Queries: `thread_sizes`' `custom` entry lists `bases`, each with `basis`,
`title` (the standard's), `classes_external`, `classes_internal` and
`designation_prefix` (`M`, `Tr`; null where the panels' Use Suggested
Designation offers none: `ThreadBasis::suggested_designation` writes
`<prefix><major>x<pitch>` in millimetres with up to four decimals).
`thread_chamfer` and `thread_undercut` take a custom thread's `basis`
beside its `major` and `pitch` (ISO metric when left out).

#### Feature definitions > thread > Thread undercuts from public tables

The `thread_undercut` query gives a size's row for the panels:

| Query | Fields | Result |
|---|---|---|
| `thread_undercut` | `designation`, `standard` (`iso_metric` when left out), `internal` (false when left out), `form` (`normal` when left out); for `custom` `major` and `pitch` instead of `designation`, and its `basis` (ISO metric when left out) | the size's undercut from the tables: `width`, `diameter`, `radius`, `clear_width` (g1 min, mm) and `angle` (30, degrees to the axis); refused for a pitch or form the tables have no row for |
