{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "interference",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/interference.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/interference.json)

Interference

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F2.b0",
    "F5.b0"
  ],
  "min_volume": 0.001,
  "query": "interference"
}
```

## Native reference text

Interference

| Query | Fields | Result |
|---|---|---|
| `interference` | `bodies` (default all; each a body uid, every placement of the body, or `{"body", "occurrence"}`, the body where that occurrence path places it, by ids or names), or `name` (a kept interference check: its bodies, all when it has none), `min_volume` (mm³, default 1e-6), `threads` (whether mating threads are recognised, [Threaded joints in the interference check](#threaded-joints-in-the-interference-check); left out: as the kept check has it, else true), `motion` with its own fields (checked while the design moves: [Interference over a motion](#interference-over-a-motion)) | `bodies` (count of the placements checked), `pairs`: `a`, `b` (body uids), `names`, `volume`, and where a component places either body `occurrences` (the two paths by ids, `""` for a root body) and `occurrence_names` (the same by names), and unless `threads` is false `kind`, `excused_volume`, `remaining_volume` and, where there are any, `threads` and `diagnostics`; `accepted`, only when the design has [accepted overlaps](#accepted-overlaps); `uncomputed` (the same fields without `volume`), only when there are [pairs whose overlap could not be computed](assemblies.md#pairs-whose-overlap-could-not-be-computed); `warning` (text for an agent) when there are such pairs, or when no `bodies` were given and the design's bodies make more than 1000 pairs |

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

- `interference`: before each pair and inside each pair's boolean (the
  geometry's `analysis::interferences` takes a progress range whose user
  break is the job's cancel, `geometry::CancelRange` in the bridge); for
  tests the job's delay (`RecomputeMonitor::set_test_delay`) makes the
  check that much longer, ending early on a cancel.

## Scripts

| Expectation | Checks |
|---|---|
| `"bodies": n` | bodies at the marker |
| `"body": "Body1"` (name or uid) | `"volume"`, `"area"` (relative `"tolerance"`, default 1e-6), `"faces"`, `"edges"` (counts), `"has_face"`, `"no_face"`, `"has_edge"`, `"no_edge"` (names), `"min"`, `"max"` (bounding box corners, the same tolerance; a coordinate given as `null` is not checked), `"bbox": {"min", "max"}`, `"center"` (of mass; `"tolerance"` in mm), `"min_face_area"` (every face has at least this area, mm²: no slivers), `"unique_faces": true` (no two of its faces have one name) |
| `"total_volume"` | all bodies |
| `"occurrence"` (a path, or an occurrence placed once) with `"body"` | the body as placed: `volume`, `area`, `center`, `bbox`, `min`, `max`; a name bodies of several components share means the body of the occurrence's component |
| `"instances"`, `"world_volume"` | the visible placed bodies: count, sum of volumes |
| `"feature": "Fillet1"` (name or uid; a name several features share is refused, [Feature names are not unique](#feature-names-are-not-unique)) | `"status"`, `"error_contains"` |
| `"parameter": "d3"` | `"value"` |
| `"sketch": "Sketch1"` (name or uid; of a shared name the only sketch) | `"regions"` (its region keys in any order), `"dof"` |
| `"query": {…}` | `"result"`: the query's answer contains it (objects: the keys given; arrays: element by element; numbers within the relative `"tolerance"`, default 1e-6; an `interference` answer's `pairs` given without `uncomputed` also require that [every pair's overlap was computed](assemblies.md#pairs-whose-overlap-could-not-be-computed)), e.g. `{"expect": {"query": {"query": "datum", "uid": "F3"}, "result": {"origin": [0, 0, 30]}}}`; `"none"` / `"some"`: no element / at least one element of the answer (an array) contains the value given, e.g. `"none": {"occurrence": "O2"}`; with `"at": "<key path>"` beside them (and no `keep` or `value_kept`), the array at that path of the answer instead, refused when there is none there: no construction plane shown, `{"expect": {"query": {"query": "timeline"}, "at": "features", "none": {"type": "construction_plane", "visible": true}}}` |
| `"body"` with `"keep": "<name>"` / `"volume_kept": "<name>"` | `keep` keeps the body's volume under the name for the later steps of the same script (`run_script` and `mitcad-cli run` alike); `volume_kept` expects the volume kept under it (relative `"tolerance"`), and refuses a name no earlier step kept. A rigid move on an opened design keeps the design's own volume, whatever it is: `[{"expect": {"body": "Body1", "keep": "plain"}}, …, {"expect": {"body": "Body1", "volume_kept": "plain", "tolerance": 1e-5}}]`. `keep` keeps the body's bounding box too; `"scaled": [x, y, z]` beside `volume_kept` expects the kept body scaled about the origin by those factors: the kept volume times their product and the kept box's corners times them, within the relative `"tolerance"` (a Scale on a reported design, whatever its size) |
| `"query": {…}` with `"at": "<key path>"` and `"keep": "<name>"` / `"value_kept": "<name>"`, `"added"` | the number at the key path of the query's answer (object keys and array indices joined by dots: `"area"`, `"bounds.min.0"`); `keep` keeps it under the name for the later steps of the same script, `value_kept` expects the number kept under it plus `"added"` (default 0; relative `"tolerance"`) and refuses a name no earlier step kept, a path without a number, or `at` without either. `"added"` beside a body's `volume_kept` expects the kept volume (times `scaled`) plus it. Two rounds added to a reported sheet, whatever its size: `[{"expect": {"query": {"query": "flat_pattern", "body": "F3.b0"}, "at": "area", "keep": "plain"}}, …, {"expect": {"query": {"query": "flat_pattern", "body": "F3.b0"}, "at": "area", "value_kept": "plain", "added": 3.8628}}]` |
| `"explain": [{query}, …]` beside any expectation | nothing while the expectation holds; when it fails, the queries are asked of the document as it is and their answers (each cut after 8000 characters; a refused query's error) are added to the failure's message, so that a failing run shows why: `{"expect": {"query": {"query": "sheet_state", "body": "F5.b0"}, "result": {"status": "valid"}, "explain": [{"query": "sheet_state", "body": "F5.b0"}, {"query": "faces", "body": "F5.b0", "geometry": true}]}}` |

## Measure

The distance between an extrusion's end face and a datum plane, and the
area of the end face:

- `Document::analysis(query, json)` (C++ `analysis`) answers `measure`,
  `properties`, `interference`, `section`, `compare_step` and `datums` as
  text (`mitcad-cli`) or pretty JSON.

### Physical Properties > How volumes and areas are computed

Every volume, area, centre of mass, mass and inertia a query gives comes
from one integration of the body's faces in the geometry facade (the
analysis library's `volume_properties` and `surface_properties`): the
`bodies` and `instances` queries' `volume`, `area` and `center`,
`properties` (Physical Properties: `volume`, `area`, `mass`,
`center_of_mass`, `inertia`), `measure`'s `volume` and `area`,
`section`'s `area`, `interference`'s `volume`, the BOM's and the reports'
masses and volumes, the print estimates ([Print
analysis](printing.md#print-analysis) and the Make tab's), the design
checks (`"volume"`, `"area"`) and the imports' reports. So the same body
gives the same value everywhere.

## Analyses

Analyses kept in the document (`core/model/src/document/analyses.rs`): the
browser's Analysis folder. Each is a `def` with a `type`:

| `type` | Default names | What it is | The `analyses` query adds |
|---|---|---|---|
| `section` | `Section1`, … | [Section Analysis](#section-analysis) | `section` {`origin`, `normal`} |
| `print` | `Print1`, … | a [print analysis](printing.md#print-analysis): its bodies, bed face and settings | `down` (the print direction at the marker) |
| `draft` | `Draft1`, … | a [draft analysis](#draft-analysis): its bodies, pull direction, flip, angle and refinement | `pull_direction` (the unit pull at the marker) |
| `point_cloud_deviation` | `Deviation1`, … | a [point cloud deviation](import-export.md#point-cloud-deviation): its cloud, body, faces, tolerance, sample count, sign and colour limit | — |
| `min_radius` | `MinRadius1`, … | a [minimum radius analysis](#minimum-radius-analysis) | — |
| `minimum_distance` | `MinDistance1`, … | a [minimum distance](#minimum-distance): its two selections' picks and its clearance | — |
| `zebra`, `curvature`, `isocurve`, `environment` | `Zebra1`, `Curvature1`, `Isocurves1`, `Environment1`, … | a [surface quality analysis](#surface-quality-analyses): its bodies and faces and its settings | a Zebra's `stripe_direction` |
| `accessibility` | `Accessibility1`, … | an [accessibility analysis](#accessibility-analysis): its bodies, method, direction or plane, flip, tool radius and obstacles | `approach` (where the tool comes from at the marker) |
| `interference` | `Interference1`, … | an [interference check](#interference) | — |
| `thickness` | `Thickness1`, … | a [thickness analysis](#thickness-analysis) | `limits` |
| `manufacturing` | `Manufacturing1`, … | a [manufacturing check](#manufacturing-check) | — |
| `curvature_comb` | `CurvatureComb1`, … | a [curvature comb](#curvature-comb) | — |
| `symmetry` | `Symmetry1`, … | a [symmetry check](#symmetry-check) | `plane` {`origin`, `normal`} |
| `surface_type` | `SurfaceType1`, … | a [surface type analysis](#surface-type-analysis): its bodies and faces | — |
| `tolerance_stack` | `ToleranceStack1`, … | a [tolerance stack](#tolerance-stack): its chain of dimensions, direction, gap and target | — |

### Section Analysis > The section query and the shapes

`analysis_shape(request)` returns a shape handle for display, null when
there is none:

| `shape` | Fields | Shape |
|---|---|---|
| `datum` | `uid` (`F3`, `xy`), `size` (default 100) | a square face, an edge or a vertex |
| `section` | `plane`, `body`, `occurrence` (optional), `curves` (default false) | the section faces, or curves |
| `clip` | `plane`, `body`, `occurrence` (optional) | the body without the half-space on the plane's normal side; what is left of its faces, edges and vertices keeps the body's names (picks on the clipped view refer to the body), faces on the plane stay whole, and the caps have no names. A body the plane does not reach is not cut: one behind the plane (touching it at most) is the body's own shape, one wholly on the normal side an empty compound |
| `interference` | `a`, `b` (each a body uid, its component's only placement, or `{"body", "occurrence"}`) | their overlap where the design places them, in the design's coordinates ([Interference](#interference)); with `"threads": true` what is left of it without the overlap of [mating threads](#threaded-joints-in-the-interference-check) |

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

- **The whole design.** An `interference` query without `bodies` over more
  than 1000 pairs (about 45 bodies; about 100 bodies, 4950 pairs, took 159 s)
  answers with `warning`, which names the bodies and pairs
  checked and asks for `bodies` next time; the check itself is the same
  (`interference_warning`).

`analysis_shape` `interference` takes `a` and `b` as uids or `{"body",
"occurrence"}` (a uid: its component's only placement) and gives their
overlap in the design's coordinates, which the application draws as it is.

### Interference > Interference checks kept in the document

An interference check is the `interference` query's check kept as an
[analysis](#analyses), so that the same check runs again while the design
changes: `"type": "interference"` (default names `Interference1`,
`Interference2`, …) with `bodies`, the bodies checked against each other
(uids, each once; a body picked at an occurrence as `{"body",
"occurrence"}` by ids). Without `bodies` (left out or empty) it checks
every body at the timeline marker when it runs, so bodies added after it
was kept are checked too. `"threads": false` keeps it without the
recognition of [mating
threads](#threaded-joints-in-the-interference-check); left out, as in the
checks kept before it was there, they are recognised. It changes no body
and no feature.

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
until it is edited or the body comes back (an undo). A body kept with its
occurrence counts as gone, with the same words and in the same count,
while that occurrence no longer places the body's component (deleted, or
placing another component since). Moving an occurrence into another
component (`reparent_occurrence`) takes the paths through it along.

## Threaded joints in the interference check

A tapped hole is bored at its thread's basic minor diameter, and a rod
with a cosmetic thread keeps its major diameter, so a screw in its hole
overlaps it by design, in the ring between the two diameters. One of the
two threads may be modelled: its teeth lie in the same ring. The
`interference` query recognises such threads and tells what of a pair's
overlap they make, what is left of it, and where two threads do not fit
each other. `"threads": false` leaves it out: the answer then has
the fields and values it had before.

```json
{"query": "interference"}
{"bodies": 2, "pairs": [{"a": "F1.b0", "b": "F3.b0", "names": ["Body1", "Body2"],
  "volume": 117.178, "excused_volume": 117.178, "remaining_volume": 0, "kind": "thread",
  "threads": [{"status": "matching",
    "external": {"side": "b", "body": "F3.b0", "name": "Thread1", "designation": "M10x1.5",
      "class": "6g", "text": "M10x1.5", "text_with_class": "M10x1.5 6g", "basis": "iso_metric",
      "major_diameter": 10, "pitch": 1.5, "starts": 1, "right_handed": true, "modeled": false},
    "internal": {"side": "a", "body": "F1.b0", "designation": "M10x1.5", "class": "6H", "…": "…"}}]}]}
```

The text answer lists the threaded joints after the interferences. The
`analysis_shape` request `interference` with `"threads": true` gives what
is left of the overlap where part of it is excused, else all of it.

## Interference over a motion

The `interference` query with a `motion` checks bodies against each other
while a joint goes over its range, or a motion study over its steps. It
moves nothing in the design.

| With a motion | Fields | Result |
|---|---|---|
| `interference` | `motion`: `{"study": name}`, or `{"joint": uid or name, "motion": "rx" \| "ry" \| "rz" \| "tx" \| "ty" \| "tz" (default: its first free one), "occurrence": a flexible occurrence's path, "from", "to"}` (mm or radians, or expressions; default: the joint's limits); `clearance` (mm, default 0: collisions only); `steps` (1 to 10 000, at least 48 are used: how many equal steps the search begins with; it does not change what is found); `time_limit` (s, default none); and `bodies`, `name`, `threads` and `min_volume` as [without a motion](#interference) | `bodies` (count), `motion`, `clearance`, `clear`, `pairs`, `overlapping`, `accepted`, `touching`, `unchecked`, `least`, `checked`, `of`, `positions`, `stopped`, `check` (below) |

One position of such a motion, for a preview:

```json
{"query": "interference", "motion": {"joint": "Hinge"}}
{"query": "interference", "motion": {"joint": "Rail", "from": 0, "to": "120 mm"}, "clearance": 0.5}
{"query": "interference", "motion": {"study": "Study1"}, "bodies": ["Arm", "Post"]}
```

**Kept in the document.** `add_analysis` takes `motion` (the joint by its
uid), `clearance` and `checked` beside `bodies` and `threads` of a [kept
check](#interference-checks-kept-in-the-document); the query's `check` is
such a definition, ready to be kept (one kept without `checked` has no
`changed`, below). The `interference` query by `name` runs
it over its motion again. `checked` holds the state of the design it was run
on, and the `analyses` query then has `changed`: whether the bodies, the
components' places and whether they are grounded, the
motion or what moves with it differ from that state. Moving the checked
joint itself is no change, nor is saving the design and opening it again; a
design opened and not recomputed yet says `false`. For a check in one flexible `occurrence` it is
the joint in that occurrence that is no change; moving it in its own component, which moves
the component's other occurrences, is one. A check whose joint or study
is gone has its `error` in words.
A check over a whole turn without limits is kept
with where the turn began, `start` in its `motion` (the query's `check` has
it, `add_analysis` and `edit_analysis` write it where it is missing), so it
goes over the same range again wherever the joint is driven.
Making an occurrence flexible or rigid is a change, and so is moving a free
part or a free joint of a flexible occurrence that the check does not move
itself. Moved by a drag, the checked joint is no change either, when the
parts it moves are held to something grounded or to the design's own
geometry.

## Accepted overlaps

| Command | Fields | Result |
|---|---|---|
| `accept_overlap` | `pairs`: `a` and `b` of each, a body as the `interference` query takes it (a uid or `{"body", "occurrence"}`); `note` (why it is meant; may be `""`, but an agent must give one); `every` (default false: the two placements given; true: every placement of both bodies); `volume_limit` (percent, default 10), `depth_limit` (mm, default 0.01); `threads` (default true, as the query's) | `accepted`: each overlap accepted, `id`, `names`, `note`, `volume`, `depth`, `volume_limit`, `depth_limit`, `every`; undo step `Accept Overlap` / `Accept 3 Overlaps` |
| `edit_accepted_overlap` | `id`, and any of `note`, `volume_limit`, `depth_limit`; the rest stays | `accepted`, as above; undo step `Edit Accepted Overlap`, none when nothing changes |
| `remove_accepted_overlap` | `ids` | none; undo step `Stop Accepting Overlap` / `Stop Accepting 3 Overlaps` |

```json
{"cmd": "accept_overlap", "pairs": [{"a": "F2.b0", "b": "F4.b0"}], "note": "H7/p6 press fit"}
{"accepted": [{"id": 1, "names": ["Plate", "Pin"], "note": "H7/p6 press fit",
  "volume": 3.141, "depth": 0.02, "volume_limit": 10, "depth_limit": 0.01, "every": false}]}

{"query": "interference"}
{"bodies": 2, "pairs": [], "accepted": [{"a": "F2.b0", "b": "F4.b0", "names": ["Plate", "Pin"],
  "volume": 3.141, "excused_volume": 0, "remaining_volume": 3.141, "kind": "solid",
  "state": "accepted", "depth": 0.02,
  "accepted": {"id": 1, "note": "H7/p6 press fit", "volume": 3.141, "depth": 0.02,
    "volume_limit": 10, "depth_limit": 0.01, "every": false}}]}
```

### Feature definitions > Assembly scope for Extrude Cut

**Exclusions are no references.** An occurrence in `excluded` or a body in
`excluded_bodies` names what the cut leaves alone, so it makes the cut a
dependent of no feature that builds that occurrence's bodies or that body:
the `dependents` query does not list the cut for them, `delete_feature`
deletes them without refusing, `delete_feature` with `"dependents": true`
does not take the cut along, and they may be suppressed or moved after the
cut. An exclusion of an occurrence that is not placed yet at the cut or
is not in the design (designs saved from Edit in Place by earlier versions
may name the assembly that was around them), or of a body that is not there at the cut, leaves nothing alone there and
does not fail it. When a delete (`delete_feature`, `delete_occurrence`,
`build_remove`) takes the excluded occurrence or body out of the design,
or the feature that made the body, the exclusion is dropped from the
scope: the cut keeps working, and the command's result has an `info`
notice about the cut (`target`: its uid) for each exclusion dropped. Undo
restores it. The real references keep their dependencies: an explicit
scope's `included` components, `participants`, `object_links`, the
profile's sketch and its projections, and planes on another component's
geometry. The cut scope is the only stored list of what something leaves
out: `combine` (its tools and `tool_links`), `split_body` (its tools and
`tool_links`), the moves (the bodies and occurrences they move), the
patterns (their objects) and Section Analysis (its plane's and axis'
occurrences) name only what they use, so what they name stays a
reference; the `interference` query's `bodies` are a query's input, not
stored in the design.

### Feature definitions > Pattern increments, boundary and overrides

- **`size_step`** (percent, a plain number; slots `direction1.size_step`,
  `size_step`, `axis2.size_step`): copy k along the direction is
  (p / 100)^k of the original's size (90: 100, 90, 81, 72.9 %; 120: 100,
  120, 144, 172.8 %), scaled about its centre as `scale` scales (the
  first object's centre of mass carried to the copy). In a grid the
  factors of the directions multiply, and with `scale` and `scales` they
  multiply too; those keep their linear formula. 100 (or left out)
  changes nothing. 0 or less, where the direction has copies, makes no
  valid copy: the pattern makes none (its elements are the original
  alone) and warns `the size per step must be more than 0 %, so the
  pattern makes no copies`. Fillets and chamfers, faces and components
  are not scaled, as with `scale`. A `thread` feature patterned with the
  feature it is on is cut again at the size each copy takes ([Thread
  features on copies of another
  size](holes-machine-elements.md#thread-features-on-copies-of-another-size)).
  Copies of features with no `scale` or `scales` are
  scaled about where the first original's tool meets the face or sketch
  plane it starts on, carried to the copy, not about its centre of mass:
  a hole's start on its face (the middle of its starts), a sketch
  profile's extrusion's centre of mass put on its start plane (the
  sketch plane, or that moved by a start offset). A smaller copy of a cut
  so still opens its face, and a smaller boss still stands on it. A
  hole's copy is built again where the copy puts it: its start on the
  face, its own depth and extent (a hole through the plate stays
  through), its diameter (and a counterbore's, countersink's or
  counterdrill's) times the copy's factor, whatever `compute` is. So is
  a hole whose size a thread, a press fit or a nut pocket sets, or with a
  `cut_scope`: a tapped hole's thread takes the size of its series (UNC
  stays UNC, a coarse metric pitch the coarse pitch, a fine one the
  nearest fine pitch, of [ISO 261's clause
  5.4](holes-machine-elements.md#finer-iso-metric-pitches-of-iso-261-clause-54)
  only for a thread of it) at or below its major diameter times the factor,
  its bore that size's minor diameter (a custom thread's major diameter
  times the factor at its pitch); a press fit keeps its `interference`
  at the scaled nominal diameter; a nut pocket's `across_flats` is
  scaled, its `depth`, `offset` and `slot` its own; a hole with a
  `cut_scope` is sized by the bodies of its component the copies cut. A
  scaled copy that cannot be built at its size (a thread with no size of
  its series that small) is left out with `copy <n> is left out: …`
  (`its thread has no standard size as small as the scaled copy in the
  same series`); the rest builds. The `threads` query lists a scaled
  copy's cosmetic thread at the size it is built with, a thread along
  part of the wall as long as the hole's; where the finished hole was scaled
  whole (its body patterned, a `scale` about the centre of mass) its
  length and offset are scaled too. A stepped parameter that sets the
  thread's length, offset or custom size gives the copy's thread its value
  there. A tapering thread lies along the copy's own cone ([Taper threads on
  copies of another
  size](holes-machine-elements.md#taper-threads-on-copies-of-another-size)). A
  hole callout of a copy, a drawing's or the model's, writes the copy's
  own sizes ([Hole callouts and the reference
  look](drawing-annotations.md#hole-callouts-and-the-reference-look)). Other features (an extrusion from an
  object, a revolve, a sweep) scale about their centre of mass. A copy of
  a cut that lies wholly inside the body and opens none of its faces is
  left out, with the warning `a scaled copy of <feature> lies wholly
  inside the body and opens none of its faces: it is left out` (`<n>
  scaled copies of <feature> lie ...: they are left out`), instead of
  leaving a hidden void. With `scale` the copies keep the centre of mass,
  as the Scaled transformation of imported designs has it, unless
  `scale_about` is `"contact"`: then both are scaled as above.

### Feature definitions > hole

- `press_fit` (optional): a press-fit hole for printed parts,
  `{"shape": "hex", "interference": "press_fit_interference"}`.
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
    parameter](printing.md#printed-fit-parameters) `press_fit_interference` (0.1 mm,
    created when a field names it); a negative one leaves a clearance;
  - `ribs` (crush ribs only, 3 to 64, 3 when left out) and `rib_height`
    (crush ribs only, 0.3 mm when left out): how far each rib stands out
    of the bore, more than half the interference so that the pin touches
    only the ribs; the bore is `diameter − interference + 2 rib_height`;
  - `angle` (optional): the section turned about the hole's axis, from
    where the first flat's normal or the first rib lies along the x axis
    projected onto the start plane (the y axis for a hole along x),
    counterclockwise about the hole's direction.

## Assembly paths

The `assembly_path` query checks the way a body goes into place, where
`interference` checks bodies only where they are: the body is slid along
a direction or turned about an axis, and the answer gives the first
position where it runs into one of the other bodies (a contact deeper
than the tolerance), the bodies and faces that meet there, and the
clearance along the path. A push-fit peg slid into its hole, a component
with a lug tried past a rim, a keyed component turned from its key angle.
It runs on the exact shapes and changes nothing.

| Query | Fields | Result |
|---|---|---|
| `assembly_path` | `body` (the body that moves, as `measure` takes a body: a uid or name, or `{"body", "occurrence"}` for an occurrence's body as that occurrence places it, by ids or names), `against` (the bodies it moves past, the same way; at least one), and either `slide` {`direction` (a vector in the design's coordinates, or an axis reference whose direction is taken: `"z"`, a construction axis, a straight edge, a cylindrical face), `distance` (mm; negative: against the direction)} or `turn` {`axis` (an axis reference, or `{"origin", "direction"}` in the design's coordinates), `angle` (radians, right-hand rule about the axis; negative: the other way)}; optional `steps` (1 to 1000 equal steps the path is measured at, default 20), `tolerance` (mm of motion of the body's farthest point, 0.000 001 to 1, default 0.001), `min_volume` (mm³, the smallest overlap that counts, as `interference`'s; zero or more, default 1e-6), `max_probes` (1 to 1 000 000 positions measured at most; default no limit) and `time_limit` (s the search may measure, more than 0 to 86 400; default 300) | `body` and `against` ({`body`, `name`, `occurrence`}), `motion` (`slide` or `turn`), `unit` (`mm` or `rad`: the unit of every position), `length`, `steps`, `tolerance`, `resolution` (the tolerance in the path's unit), `hit` (null: the body goes all the way; else {`step` (the first step at or past the contact deeper than the tolerance; 0 when the body overlaps another before it moves), `at` (the furthest position found clear: how far the body goes, within `resolution` of the contact; `at_deg` too for a turn), `contact` (the first position found overlapping), `at_start`, `bodies` ({`body`, `name`, `occurrence`, `volume_at_step`: mm³ of overlap at that step} the bodies it runs into), `faces` ({`moving_face`, `face` (topological names), `body`, `occurrence`, `distance`, `on_moving`, `on_other`} the pairs of faces that meet, measured at `at`), `point` (where they meet, design coordinates), `faces_error` when the kernel could not measure the faces}), `min_clearance` ({`clearance` (mm), `at`, `closest` (the body nearest there)}: the smallest clearance before the hit, 0 with a hit; null when the body overlaps at the start), `path` ({`at`, `clearance`} at each step from the start up to the hit), `touches_at_end` (the body meets another within the tolerance of the path's end: its seat, no hit), `certified`, `probes` (positions measured), `stopped` (null: the search ran to its end; else {`limit` (`probes` or `time`), `checked_to` (the path is checked from the start up to this position), `message` (for an agent)}: a partial answer) |

## Interference checks

The `interference` query, an interference check kept in the document as
an [analysis](construction-measure.md#analyses) and the `analysis_shape`
request `interference` check bodies against each other for overlaps.
Those names belong to the construction and measure topic
(`construction-measure.md`); this section gives what they do in an
assembly: where the bodies are placed, and the kept check.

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

`analysis_shape` `interference` takes `a` and `b` as uids or `{"body",
"occurrence"}` (a uid: its component's only placement) and gives their
overlap in the design's coordinates, which the application draws as it
is.

### Interference checks > Interference checks kept as analyses

An interference check is the `interference` query's check kept as an
[analysis](construction-measure.md#analyses), so that the same check
runs again while the design changes: `"type": "interference"` (default
names `Interference1`, `Interference2`, …) with `bodies`, the bodies
checked against each other (each once: a plain body as its uid, a body
picked at an occurrence as `{"body", "occurrence"}` by ids, as
[Interference where the design places the
bodies](#interference-where-the-design-places-the-bodies) says). Without
`bodies` (left out or empty) it checks every body at the timeline marker
when it runs, so bodies added after it was kept are checked too. It
changes no body and no feature. A design file whose check lists plain
uids only reads as it is.

- **Running it.** The `interference` query with `name` runs a kept check
  on its bodies and answers as for `bodies` given; with both `name` and
  `bodies` it is refused, as is a name that is no interference check.

## Pairs whose overlap could not be computed

The `interference` query ([Interference
checks](#interference-checks)) answers for every pair it can. A pair is
one it could not compute when its boolean fails, or when the common
volume comes out empty although a point lies more than 0.002 mm inside
both bodies. Both are answered the same way, and the other pairs are
still checked and listed:

```json
{"bodies": 3,
 "pairs": [{"a": "F2.b0", "b": "F4.b0", "names": ["Body1", "Body2"], "volume": 500.0}],
 "uncomputed": [{"a": "F4.b0", "b": "F6.b0", "names": ["Body2", "Body3"]}],
 "warning": "The overlap of Body2 and Body3 could not be computed: they are not known to be clear of each other."}
```

- `uncomputed` has the fields of `pairs` without `volume` (`occurrences`
  and `occurrence_names` where a component places either body). It is
  there only when there is such a pair, so an answer without it is
  complete. Empty `pairs` beside `uncomputed` do not mean that the bodies
  are clear of each other.

- `warning` names the two bodies of each such pair, a body of a component
  with its occurrence (`Body1 (Pin:2)`). The warning about a check of the
  whole design over more than 1000 pairs follows it when both apply.

- The text form (`mitcad-cli`'s analysis output) ends with the same
  warning.

- A script's expectation of an `interference` answer that gives `pairs`
  and no `uncomputed` fails when the answer has `uncomputed`.

- What needs every pair's answer is refused instead (`the overlap of two
  of the bodies could not be computed`): the `analysis_shape` request
  `interference`, the `assembly_path` query, and the folded sheet's check
  of an extended edge against the body.

## Links between components in copies and moves

- **What is kept beside the timeline follows an occurrence made unique**
  the same way: analyses, annotations, comments, decals, selection sets,
  print plates, point clouds, contact sets, Isolate (a Display State's
  too), explode views, and the views, dimensions and other picks of
  drawings, with the edge or axis a local section's depth is measured to
  and the edges projected into a view's sketches. A path through the
  occurrence leads to the copy's parts, and the bodies, faces and edges
  named at its end are the copy's, so each shows what it showed. A comment
  on a feature of the timeline stays on that feature. Without an
  occurrence path:
  - a component's only placement is the copy's when it was in the
    occurrence;
  - a body that stands for each of its placements (an `interference`
    check's body, an `accessibility` obstacle, a body a drawing view
    records) gets the copy's body beside it;
  - an analysed body (`bodies` of a `draft`, `zebra`, `print` or another
    analysis) is the copy's when the first placement shown, at which it is
    analysed, was in the occurrence;
  - a face that a Combine or a Derive brought from the occurrence into
    another body has the name that body gives it now.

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

```json
{"query": "interference", "motion": {"joint": "Hinge", "motion": "rz", "from": 0, "to": "90 deg"}, "clearance": 0.5}
{"query": "motion_pose", "motion": {"study": "Study1"}, "at": 12.5}
```

Code: `core/model/src/document/checked_motion.rs` (`MotionPoser`). Tests:
`core/model-tests/joints/src/interference_motion_7238_tests.rs`.

### Modeled Threads of a library component > The threads of linked bodies

- The `interference` query reads the same threads ([Threaded joints in the
  interference
  check](construction-measure.md#threaded-joints-in-the-interference-check)).
  A modeled thread is in the body and is not listed.

## The threads CAM reads from the design

CAM takes the threads of a setup's bodies from the resolver of the
`interference` and `threads` queries, by body and face: a Hole
feature's or a Thread feature's, cosmetic or modelled, of this design, of a
linked one or of a library part, on the copies patterns and mirrors made and
on machined occurrences. On a copy at another size it is the size of the
thread's series that suits the copy. They are read once for each revision of
the design. That resolver takes a modelled thread of this design along with
its wall's history: the moves, scales and joins of the bodies it was on
since, so Threading and Thread Milling take it from a picked face there too.
It leaves out the modelled threads of a pattern's copies at another size and
of faces that a pattern put a Thread feature on by their places; `cam_holes`
reads those by the wall's name (`Document::wall_threads`).

## Narrow gaps between bodies printed in place

Parts printed in place (a hinge and its pin, a captive part)
fuse when the gap between them is under about 0.3 mm. `interference` finds
bodies that overlap; `print_min_gap` finds those that lie too close where
they do not touch. It is an analysis only: no body, feature or export
changes. The logic is Rust (`print_analysis::gap_candidates`, `gap_kind`,
`face_gap`, the query in `api/print.rs`); the distances are the kernel's
exact ones (`Kernel::measure_between` of the two whole bodies, the same
minimum distance `measure` gives, and for bodies that touch
`Kernel::face_separations`, the same distance between pairs of their
faces).

| Query | Fields | Result |
|---|---|---|
| `print_min_gap` | `bodies` (body uids; empty or left out: the printed bodies at the marker, solids and mesh bodies), or `plate` (a [print plate](#print-plates) by id or name: the printed bodies that print on it; not both), `gap` (mm, greater than zero; left out: the design's user parameter `print_in_place_gap` when it is a length greater than zero, else 0.3 mm) | `gap`, `gap_from` (`query`, `parameter` or `default`), `bodies` (how many were checked), `pairs`: [{`a`, `b` (body uids), `names`, `distance` (mm), `on_a`, `on_b` (the closest points, design coordinates), `touches` (the bodies touch elsewhere: the gap is beside their contact)}], the closest first, `closest` (the smallest distance, `null` without pairs), `touching` (pairs that touch or overlap; their contact is `interference`'s), `unmeasured` (pairs that touch whose faces the kernel could not measure: a narrow gap beside their contact is not ruled out) |
