{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "plane_geometry",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/plane_geometry.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/plane_geometry.json)

Scripts

## Native reference text

## Scripts

`run_script` (`mitcad-cli run`) takes an array of steps: commands,
comments (`{"comment": "…"}`) and expectations (`{"expect": {…}}`), which
check the document after the steps before them. Examples:
`tools/cli/tests/*.json`.

| Expectation | Checks |
|---|---|
| `"bodies": n` | bodies at the marker |
| `"body": "Body1"` (name or uid) | `"volume"`, `"area"` (relative `"tolerance"`, default 1e-6), `"faces"`, `"edges"` (counts), `"has_face"`, `"no_face"` (mitcad#1588), `"has_edge"`, `"no_edge"` (names), `"min"`, `"max"` (bounding box corners, the same tolerance), `"bbox": {"min", "max"}`, `"center"` (of mass; `"tolerance"` in mm), `"min_face_area"` (every face has at least this area, mm²: no slivers) |
| `"total_volume"` | all bodies |
| `"occurrence"` (a path, or an occurrence placed once) with `"body"` | the body as placed: `volume`, `area`, `center`, `bbox`, `min`, `max` |
| `"instances"`, `"world_volume"` | the visible placed bodies: count, sum of volumes |
| `"feature": "Fillet1"` (name or uid; a name several features share is refused, [Feature names are not unique](#feature-names-are-not-unique-mitcad1107)) | `"status"`, `"error_contains"` |
| `"parameter": "d3"` | `"value"` |
| `"sketch": "Sketch1"` (name or uid; of a shared name the only sketch) | `"regions"` (its region keys in any order), `"dof"` |
| `"query": {…}` | `"result"`: the query's answer contains it (objects: the keys given; arrays: element by element; numbers within the relative `"tolerance"`, default 1e-6), e.g. `{"expect": {"query": {"query": "datum", "uid": "F3"}, "result": {"origin": [0, 0, 30]}}}`; `"none"` / `"some"` (mitcad#1702): no element / at least one element of the answer (an array) contains the value given, e.g. `"none": {"occurrence": "O2"}` |
| `"body"` with `"keep": "<name>"` / `"volume_kept": "<name>"` (mitcad#2568) | `keep` keeps the body's volume under the name for the later steps of the same script (`run_script` and `mitcad-cli run` alike); `volume_kept` expects the volume kept under it (relative `"tolerance"`), and refuses a name no earlier step kept. A rigid move on an opened design keeps the design's own volume, whatever it is: `[{"expect": {"body": "Body1", "keep": "plain"}}, …, {"expect": {"body": "Body1", "volume_kept": "plain", "tolerance": 1e-5}}]` |

A spline in a query's answer (`degree`, `control`, `weights`, `knots`, as
the `sketch` and `plane_geometry` queries give a curve) is compared by
where it runs with `"runs"` in its expected geometry (mitcad#1669):
`{"geometry": {"runs": {"ends": [[52, 6], [68, 6]], "through": [[60, 10]],
"length": 18.5459}}}`: its two ends in either order, points it passes
through (the nearest point of the curve) and its length, each within the
`"runs"` object's own `"tolerance"` in millimetres (default 1e-6), not the
expectation's relative one. A spline the kernel approximates (where two
surfaces cross) has other control points, knots and parameters on another
platform along the same path, so an expectation names where it runs
instead of pinning those (`cli.plane_geometry_bodies`). Lines, circles,
arcs and vertices are compared by their values as before.

The first failing step stops the script: `steps[4]: expected Body1 to have
volume 48000, got 47961.37`.

A step `{"preview": {"cmd": "add_feature", "def": {…}}}` (or an
`edit_feature` command, mitcad#2444; a step with no `cmd` whose `preview`
is an object, so a command's own `"preview": true`, as `sketch3d.drag`
takes it, stays the command's) evaluates the command as a command
panel's [preview](#preview) does, committing nothing; the same command
sent next commits what the preview computed. A preview whose `status` is
not `ok` fails the script. With `mitcad-cli run --timings` its line is
`Timing steps[5] preview sheet_flange: 12.40 ms`, so a script times a
panel's previews and its OK apart (`cli.sheet_flange_plate_timing`).


## The key of a sketch's body geometry

`{"query": "plane_geometry_key", "sketch": "F3"}` answers
`{"key": "<32 hex digits>"}`, a fingerprint of what the sketch's
[`plane_geometry`](commands-2.md#body-geometry-in-a-sketchs-plane) query reads: the
sketch's frame and, for each body it looks at, the body, the version of
its shape (the result that made it), the occurrence path it is seen at
and the transform into the sketch's coordinates. The same key means the
same `plane_geometry` answer, in the plane and with `out_of_plane`
alike, so a client keeps what it read while the key stays. An edit of
the sketch itself (an entity, a constraint or a dimension added) changes
the document's revision but not the key, as the bodies before the sketch
stay; a body before it built again differently, shown or hidden (by its
light bulb or by Isolate, mitcad#1702), or an occurrence moved changes it. The key is cheap (no kernel call), unlike
the out-of-plane answer of a large assembly: hundreds of thousands of
items, seconds to list. Refused as `plane_geometry` is: an unknown
feature, one that is not a sketch, a sketch with no plane yet. Tests:
`core/model-tests/analysis/src/plane_geometry_tests.rs`
(`plane_geometry_key_*`).
