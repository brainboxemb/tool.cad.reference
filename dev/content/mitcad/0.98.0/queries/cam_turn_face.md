{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "cam_turn_face",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/cam_turn_face.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/cam_turn_face.json)

Turn Threading from the thread table and the picked face

## Upstream example (not replay-verified)

```json
{
  "input": {
    "body": "F2.b0",
    "face": "F2:side(c1)",
    "kind": "face"
  },
  "query": "cam_turn_face",
  "setup": 2
}
```

## Native reference text

Turn Threading from the thread table and the picked face

| Query | Arguments | Result |
|---|---|---|
| `cam_turn_face` | `setup` (a lathe setup), `input` (`{"kind": "face", "body", "face", "occurrence"}`), `inside` (false), `sub_spindle` (false: the main spindle's work coordinates) | The face in the setup's work coordinates as the generation measures a threaded face for the values left out, and as the panel fills Z Start, Z End and X1 from it: `z_start` (towards the face), `z_end` (towards the chuck), `diameter` (the largest outside, the smallest in a bore); `thread` when the model has one on the face ([The threads CAM reads from the design](manufacturing.md#the-threads-cam-reads-from-the-design)). Refused in words: a setup not on a lathe, a body not in the design, a face not on the turned profile |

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

## The threads CAM reads from the design

- `cam_turn_face` adds `thread` when the model has one on the face:
  `{standard, designation (both null for a size of its own), words ("M20x1.5
  LH"), pitch, diameter (the crest: the major diameter outside, the minor
  inside), hand: right|left, inside, starts, modelled, z_start, z_end}`, its
  own ends in the work's Z. Of a modelled thread the answer's own `z_start`,
  `z_end` and `diameter` are the thread's.
