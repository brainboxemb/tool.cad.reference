{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "assembly_path",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/assembly_path.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/assembly_path.json)

Assembly paths

## Native reference text

Assembly paths

| Query | Fields | Result |
|---|---|---|
| `assembly_path` | `body` (the body that moves, as `measure` takes a body: a uid or name, or `{"body", "occurrence"}` for an occurrence's body as that occurrence places it, by ids or names), `against` (the bodies it moves past, the same way; at least one), and either `slide` {`direction` (a vector in the design's coordinates, or an axis reference whose direction is taken: `"z"`, a construction axis, a straight edge, a cylindrical face), `distance` (mm; negative: against the direction)} or `turn` {`axis` (an axis reference, or `{"origin", "direction"}` in the design's coordinates), `angle` (radians, right-hand rule about the axis; negative: the other way)}; optional `steps` (1 to 1000 equal steps the path is measured at, default 20), `tolerance` (mm of motion of the body's farthest point, 0.000 001 to 1, default 0.001), `min_volume` (mm³, the smallest overlap that counts, as `interference`'s; zero or more, default 1e-6), `max_probes` (1 to 1 000 000 positions measured at most; default no limit) and `time_limit` (s the search may measure, more than 0 to 86 400; default 300) | `body` and `against` ({`body`, `name`, `occurrence`}), `motion` (`slide` or `turn`), `unit` (`mm` or `rad`: the unit of every position), `length`, `steps`, `tolerance`, `resolution` (the tolerance in the path's unit), `hit` (null: the body goes all the way; else {`step` (the first step at or past the contact deeper than the tolerance; 0 when the body overlaps another before it moves), `at` (the furthest position found clear: how far the body goes, within `resolution` of the contact; `at_deg` too for a turn), `contact` (the first position found overlapping), `at_start`, `bodies` ({`body`, `name`, `occurrence`, `volume_at_step`: mm³ of overlap at that step} the bodies it runs into), `faces` ({`moving_face`, `face` (topological names), `body`, `occurrence`, `distance`, `on_moving`, `on_other`} the pairs of faces that meet, measured at `at`), `point` (where they meet, design coordinates), `faces_error` when the kernel could not measure the faces}), `min_clearance` ({`clearance` (mm), `at`, `closest` (the body nearest there)}: the smallest clearance before the hit, 0 with a hit; null when the body overlaps at the start), `path` ({`at`, `clearance`} at each step from the start up to the hit), `touches_at_end` (the body meets another within the tolerance of the path's end: its seat, no hit), `certified`, `probes` (positions measured), `stopped` (null: the search ran to its end; else {`limit` (`probes` or `time`), `checked_to` (the path is checked from the start up to this position), `message` (for an agent)}: a partial answer) |

## Long live queries as model jobs

A live `model_query` (docs/mcp.md) reads the window's document on its UI
thread. The analyses that check exact geometry across many bodies or many
positions run on the model's worker as a model job instead, as the
application's own analyses do: `interference`, `assembly_path`,
`contact_check`, `print_overhangs`, `print_thickness`, `print_min_gap`,
`draft_analysis`, `point_cloud_deviation`, `min_radius_analysis`,
`accessibility_analysis`, `thickness_analysis` and `manufacturing_check`
(unless its `check` is `false`)
(`mitcad_mcp::query_jobs::JOB_QUERIES`; the bridge's `mcp_query_job`
names the job of a checked query, empty for one read inline). So does
`sheet_folding` when it looks for a collision (`"collision": true`); a
stage alone is read inline. Their
result is the same as read inline; quick reads stay inline, since a job
stops the background evaluation while it runs.

In a job the query stops on the job's cancel and is rejected as
cancelled:

- `assembly_path`: between probes, and inside a probe's overlap
  boolean (`Kernel::interruptible`); for tests the job's delay makes each
  probe that much longer.

## Interference

The `interference` query, a kept interference check and the
`analysis_shape` request `interference` check each body where the design
places it, as `measure` and `assembly_path` do: a body of a component is
moved by its occurrence's transform (nested occurrences' translations and
rotations, a flexed joint's position) before the pairs are checked, so
moving an occurrence moves its bodies in the check. A component placed
twice is two bodies to check, also against each other: two placements of
one body can overlap, also in a design with a single body definition.
Overlap volumes are integrated as [How volumes and areas are
computed](#how-volumes-and-areas-are-computed) says.

## Interference over a motion

The answer:

- **Nothing is passed over silently.** Between two positions the clearance
  changes at most by the way the pair's points move against each other, for a
  turn and a slide at once too. A span whose clearances add up to that way
  has no contact in it; any other is halved until it is ruled out. A face
  that only slides along itself (a pin in its hole, a carriage on its rail)
  is ruled out by its surface. A span that stays undecided is in `unchecked`,
  and the answer is not `clear`. [`assembly_path`](assemblies.md#assembly-paths)
  rules out, halves and refines with the same functions.

## Assembly paths

The `assembly_path` query checks the way a body goes into place, where
`interference` checks bodies only where they are: the body is slid along
a direction or turned about an axis, and the answer gives the first
position where it runs into one of the other bodies (a contact deeper
than the tolerance), the bodies and faces that meet there, and the
clearance along the path. A push-fit peg slid into its hole, a component
with a lug tried past a rim, a keyed component turned from its key angle.
It runs on the exact shapes and changes nothing.

```json
{"query": "assembly_path", "body": "Peg", "against": ["Plate"], "slide": {"direction": [0, 0, -1], "distance": 10}, "steps": 10}
{"query": "assembly_path", "body": {"body": "F11.b0", "occurrence": "Shaft:1"}, "against": [{"body": "F8.b0", "occurrence": "Hub:1"}], "turn": {"axis": {"origin": [100, 0, 0], "direction": [0, 0, 1]}, "angle": 0.1}}
```

### Interference checks > Interference where the design places the bodies

The `interference` query, a kept interference check and the
`analysis_shape` request `interference` check each body where the design
places it, as `measure` and `assembly_path` do: a body of a component is
moved by its occurrence's transform (nested occurrences' translations
and rotations, a flexed joint's position) before the pairs are checked,
so moving an occurrence moves its bodies in the check. A component
placed twice is two bodies to check, also against each other: two
placements of one body can overlap, also in a design with a single body
definition.

## Pairs whose overlap could not be computed

The `interference` query ([Interference
checks](#interference-checks)) answers for every pair it can. A pair is
one it could not compute when its boolean fails, or when the common
volume comes out empty although a point lies more than 0.002 mm inside
both bodies. Both are answered the same way, and the other pairs are
still checked and listed:

- What needs every pair's answer is refused instead (`the overlap of two
  of the bodies could not be computed`): the `analysis_shape` request
  `interference`, the `assembly_path` query, and the folded sheet's check
  of an extended edge against the body.

## Joints and motion studies checked for collisions

Whether bodies run into each other, or come closer than wanted, while a
joint goes over its range or a motion study over its steps is asked with the
`interference` query's `motion`
([Interference over a
motion](construction-measure.md#interference-over-a-motion)), which also tells a clear motion's least clearance.
`motion_pose` gives where one position of the motion puts the occurrences;
`play_study` and `drive_joint` keep it. The motion is the playback's (motion
links, constraints and flexible occurrences follow), but it goes on through
the contacts of contact sets. `assembly_path` ([Assembly
paths](#assembly-paths)) stays for a body on its way into place.
