{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "interference",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/interference.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/interference.json)

Queries \> Analysis queries

## Native reference text

Queries > Analysis queries

| Query | Fields | Result |
|---|---|---|
| `interference` | `bodies` (default all; each a body uid, every placement of the body, or `{"body", "occurrence"}`, the body where that occurrence path places it, by ids or names; [mitcad#2685](#interference-where-the-design-places-the-bodies-mitcad2685)), or `name` (a kept interference check: its bodies, all when it has none; [mitcad#2664](#interference-checks-kept-in-the-document-mitcad2664)), `min_volume` (mm³, default 1e-6) | `bodies` (count of the placements checked), `pairs`: `a`, `b` (body uids), `names`, `volume`, and where a component places either body `occurrences` (the two paths by ids, `""` for a root body) and `occurrence_names` (the same by names); `warning` (text for an agent) when no `bodies` were given and the design's bodies make more than 1000 pairs ([Long analyses bounded](#long-analyses-bounded-mitcad2577)) |

#### Feature definitions > extrude > Assembly scope for Extrude Cut

Exclusions are no references (mitcad#1236). An occurrence in `excluded` or a
body in `excluded_bodies` names what the cut leaves alone, so it makes the cut
a dependent of no feature that builds that occurrence's bodies or that body:
the `dependents` query does not list the cut for them, `delete_feature`
deletes them without refusing, `delete_feature` with `"dependents": true`
does not take the cut along, and they may be suppressed or moved after the
cut. An exclusion of an occurrence that is not placed yet at the cut, or of a
body that is not there at the cut, leaves nothing alone there and does not
fail it. When a delete (`delete_feature`, `delete_occurrence`, `build_remove`) takes the
excluded occurrence or body out of the design, or the feature that made the
body, the exclusion is dropped from the scope: the cut keeps working, and the
command's result has an `info` notice about the cut (`target`: its uid) for
each exclusion dropped. Undo restores it. The real references keep their
dependencies: an explicit scope's `included` components, `participants`,
`object_links`, the profile's sketch and its projections, and planes on
another component's geometry. The cut scope is the only stored list of what
something leaves out: `combine` (its tools and `tool_links`), `split_body`
(its tools and `tool_links`), the moves (the bodies and occurrences they
move), the patterns (their objects) and Section Analysis (its plane's and
axis' occurrences) name only what they use, so what they name stays a
reference; the `interference` query's `bodies` are a query's input, not
stored in the design.

### Feature definitions > hole

- `press_fit` (optional, mitcad#1517): a press-fit hole for printed
  parts, `{"shape": "hex", "interference": "press_fit_interference"}`.
  `diameter` is then the nominal diameter of the pin or bearing that goes
  in, and the hole's section runs along the whole hole, which has a flat
  bottom (`tip_angle` and `flat` are not used):
  - `shape`: `hex` or `square` (a regular hexagon or square whose flats
    touch a circle of `diameter − interference`: flats that grip a pin),
    or `crush_ribs` (a round bore with small triangular ribs evenly
    spaced round it, their tips on a circle of `diameter − interference`,
    each rib's base on the bore twice its height wide; the pin or bearing
    crushes them as it goes in, for parts assembled once);
  - `interference`: on the diameter, usually the [printed fit
    parameter](commands-2.md#printed-fit-parameters) `press_fit_interference` (0.1 mm,
    created when a field names it); a negative one leaves a clearance;
  - `ribs` (crush ribs only, 3 to 64, 3 when left out) and `rib_height`
    (crush ribs only, 0.3 mm when left out): how far each rib stands out
    of the bore, more than half the interference so that the pin touches
    only the ribs; the bore is `diameter − interference + 2 rib_height`;
  - `angle` (optional): the section turned about the hole's axis, from
    where the first flat's normal or the first rib lies along the x axis
    projected onto the start plane (the y axis for a hole along x),
    counterclockwise about the hole's direction.

### Queries > Analysis queries

- `Document::analysis(query, json)` (C++ `analysis`) answers
  `properties`, `measure`, `interference`, `section`, `compare_step` and
  `datums` as text (`mitcad-cli`) or pretty JSON.

`analysis_shape(request)` returns a shape handle for display, null when
there is none:

| `shape` | Fields | Shape |
|---|---|---|
| `datum` | `uid` (`F3`, `xy`), `size` (default 100) | a square face, an edge or a vertex |
| `section` | `plane`, `body`, `occurrence` (optional), `curves` (default false) | the section faces, or curves |
| `clip` | `plane`, `body`, `occurrence` (optional) | the body without the half-space on the plane's normal side; what is left of its faces, edges and vertices keeps the body's names (picks on the clipped view refer to the body), faces on the plane stay whole, and the caps have no names. A body the plane does not reach is not cut (mitcad#438): one behind the plane (touching it at most) is the body's own shape, one wholly on the normal side an empty compound |
| `interference` | `a`, `b` (each a body uid, its component's only placement, or `{"body", "occurrence"}`) | their overlap where the design places them, in the design's coordinates (mitcad#2685) |

## How volumes and areas are computed

Every volume, area, centre of mass, mass and inertia a query gives comes
from one integration of the body's faces in the geometry facade (the
analysis library's `volume_properties` and `surface_properties`,
mitcad#140): the `bodies` and `instances` queries' `volume`, `area` and
`center`, `properties` (Physical Properties: `volume`, `area`, `mass`,
`center_of_mass`, `inertia`), `measure`'s `volume` and `area`,
`section`'s `area`, `interference`'s `volume`, the BOM's and the
reports' masses and volumes, the print estimates ([Print analysis](commands-2.md#print-analysis) and
the Make tab's), the design checks (`"volume"`, `"area"`) and the
imports' reports. So the same body gives the same value everywhere.

## Narrow gaps between bodies printed in place

mitcad#1519: parts printed in place (a hinge and its pin, a captive part)
fuse when the gap between them is under about 0.3 mm. `interference` finds
bodies that overlap; `print_min_gap` finds those that lie too close where
they do not touch. It is an analysis only: no body, feature or export
changes. The logic is Rust (`print_analysis::gap_candidates`, `gap_kind`,
`face_gap`, the query in `api/print.rs`); the distances are the kernel's
exact ones (`Kernel::measure_between` of the two whole bodies, the same
minimum distance `measure` gives, and for bodies that touch
`Kernel::face_separations`, the same distance between pairs of their
faces, mitcad#1672).

| Query | Fields | Result |
|---|---|---|
| `print_min_gap` | `bodies` (body uids; empty or left out: the printed bodies at the marker, solids and mesh bodies), or `plate` (a [print plate](#print-plates) by id or name: the printed bodies that print on it; not both), `gap` (mm, greater than zero; left out: the design's user parameter `print_in_place_gap` when it is a length greater than zero, else 0.3 mm) | `gap`, `gap_from` (`query`, `parameter` or `default`), `bodies` (how many were checked), `pairs`: [{`a`, `b` (body uids), `names`, `distance` (mm), `on_a`, `on_b` (the closest points, design coordinates), `touches` (the bodies touch elsewhere: the gap is beside their contact)}], the closest first, `closest` (the smallest distance, `null` without pairs), `touching` (pairs that touch or overlap; their contact is `interference`'s), `unmeasured` (pairs that touch whose faces the kernel could not measure: a narrow gap beside their contact is not ruled out) |

## Assembly paths

The `assembly_path` query (mitcad#1737) checks the way a body goes into
place, where `interference` checks bodies only where they are: the body
is slid along a direction or turned about an axis, and the answer gives
the first position where it runs into one of the other bodies (a contact
deeper than the tolerance), the bodies and faces that meet there, and the
clearance along the path. A push-fit peg slid into its hole, a part with
a lug tried past a rim, a keyed part turned from its key angle. It runs
on the exact shapes and changes nothing.

| Query | Fields | Result |
|---|---|---|
| `assembly_path` | `body` (the body that moves, as `measure` takes a body: a uid or name, or `{"body", "occurrence"}` for an occurrence's body as that occurrence places it, by ids or names), `against` (the bodies it moves past, the same way; at least one), and either `slide` {`direction` (a vector in the design's coordinates, or an axis reference whose direction is taken: `"z"`, a construction axis, a straight edge, a cylindrical face), `distance` (mm; negative: against the direction)} or `turn` {`axis` (an axis reference, or `{"origin", "direction"}` in the design's coordinates), `angle` (radians, right-hand rule about the axis; negative: the other way)}; optional `steps` (1 to 1000 equal steps the path is measured at, default 20), `tolerance` (mm of motion of the body's farthest point, 0.000 001 to 1, default 0.001), `min_volume` (mm³, the smallest overlap that counts, as `interference`'s; default 1e-6), `max_probes` (1 to 1 000 000 positions measured at most; default no limit) and `time_limit` (s the search may measure, more than 0 to 86 400; default 300) | `body` and `against` ({`body`, `name`, `occurrence`}), `motion` (`slide` or `turn`), `unit` (`mm` or `rad`: the unit of every position), `length`, `steps`, `tolerance`, `resolution` (the tolerance in the path's unit), `hit` (null: the body goes all the way; else {`step` (the first step at or past the contact deeper than the tolerance; 0 when the body overlaps another before it moves), `at` (the furthest position found clear: how far the body goes, within `resolution` of the contact; `at_deg` too for a turn), `contact` (the first position found overlapping), `at_start`, `bodies` ({`body`, `name`, `occurrence`, `volume_at_step`: mm³ of overlap at that step} the bodies it runs into), `faces` ({`moving_face`, `face` (topological names), `body`, `occurrence`, `distance`, `on_moving`, `on_other`} the pairs of faces that meet, measured at `at`), `point` (where they meet, design coordinates), `faces_error` when the kernel could not measure the faces}), `min_clearance` ({`clearance` (mm), `at`, `closest` (the body nearest there)}: the smallest clearance before the hit, 0 with a hit; null when the body overlaps at the start), `path` ({`at`, `clearance`} at each step from the start up to the hit), `touches_at_end` (the body meets another within the tolerance of the path's end: its seat, no hit), `certified`, `probes` (positions measured), `stopped` (null: the search ran to its end; else {`limit` (`probes` or `time`), `checked_to` (the path is checked from the start up to this position), `message` (for an agent)}: a partial answer) |

## Long live queries as model jobs

A live `model_query` (docs/mcp.md) reads the window's document on its UI
thread. The analyses that check exact geometry across many bodies or many
positions run on the model's worker as a model job instead, as the
application's own analyses do: `interference`, `assembly_path`,
`contact_check`, `print_overhangs`, `print_thickness`, `print_min_gap`,
`draft_analysis`, `point_cloud_deviation`, `min_radius_analysis`,
`accessibility_analysis` (mitcad#2638) and `thickness_analysis`
(`mitcad_mcp::query_jobs::JOB_QUERIES`; the bridge's `mcp_query_job`
names the job of a checked query, empty for one read inline). Their
result is the same as read inline; quick reads stay inline, since a job
stops the background evaluation while it runs.

In a job the query stops on the job's cancel and is rejected as
cancelled:

- `interference`: before each pair and inside each pair's boolean (the
  geometry's `analysis::interferences` takes a progress range whose user
  break is the job's cancel, `geometry::CancelRange` in the bridge); for
  tests the job's delay (`RecomputeMonitor::set_test_delay`) makes the
  check that much longer, ending early on a cancel.

## Long analyses bounded

What made the long analyses of [Long live queries as model
jobs](#long-live-queries-as-model-jobs-mitcad2540) long, and what bounds
them now:

- **Whole-design interference.** An `interference` query without
  `bodies` over more than 1000 pairs (about 45 bodies; about 100 bodies,
  4950 pairs, took 159 s) answers with `warning`, which names the bodies
  and pairs checked and asks for `bodies` next time; the check itself is
  the same.

## Interference checks kept in the document

An interference check is the `interference` query's check kept as an
[analysis](#analyses), so that the same check runs again while the design
changes: `"type": "interference"` (default names `Interference1`,
`Interference2`, …) with `bodies`, the bodies checked against each other
(uids, each once; a body picked at an occurrence as `{"body",
"occurrence"}` by ids, [mitcad#2685](#interference-where-the-design-places-the-bodies-mitcad2685)).
Without `bodies` (left out or empty) it checks every
body at the timeline marker when it runs, so bodies added after it was
kept are checked too. It changes no body and no feature.

The `interference` query with `name` runs a kept check on its bodies and
answers as for `bodies` given; with both `name` and `bodies` it is refused,
as is a name that is no interference check. Other fields of the
definition, and a body listed twice, are refused in commands and in
design files. `add_analysis` and `edit_analysis` refuse a body that is not
there at the marker. While a kept check's body is gone (deleted, or past
the marker) the `analyses` query gives its `error` in words without the
body's id ("one of its bodies is not in the design at the timeline
marker: edit the check to choose its bodies again", "2 of its bodies …"),
the query by its name is refused with the same words, and the check stays
until it is edited or the body comes back (an undo). A body's occurrence
that is gone (deleted, or placing another component since) is said the
same way, after the gone bodies: "the occurrence of one of its bodies is
not in the design at the timeline marker: edit the check to choose its
bodies again", "the occurrences of 2 of its bodies …". Moving an
occurrence into another component (`reparent_occurrence`) takes the paths
through it along.

## Interference where the design places the bodies

The `interference` query, a kept interference check and the
`analysis_shape` request `interference` check each body where the design
places it, as `measure` and `assembly_path` do: a body of a component is
moved by its occurrence's transform (nested occurrences' translations and
rotations, a flexed joint's position) before the pairs are checked, so
moving an occurrence moves its bodies in the check. A component placed
twice is two bodies to check, also against each other: two placements of
one body can overlap, also in a design with a single body definition.

`analysis_shape` `interference` takes `a` and `b` as uids or `{"body",
"occurrence"}` (a uid: its component's only placement) and gives their
overlap in the design's coordinates, which the application draws as it is.
