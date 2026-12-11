{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "terrain_volume",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/terrain_volume.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/terrain_volume.json)

Survey point clouds: large files, boundaries and cleanup

## Native reference text

## Survey point clouds: large files, boundaries and cleanup

Follow-up of "Survey point clouds" above.

**Bounded memory.** A full or sampled import streams its file; the memory
it holds does not grow with the file: Most Points holds the points kept,
All Points one chunk and the display sample (at most `display_points`).
`insert_point_cloud`'s progress counts the megabytes read of the file's
megabytes (a text file's twice) with the monitor's feature
`Megabytes read`, so the application's progress shows "Megabytes read
(120 of 10240)"; a test's job delay (`RecomputeMonitor::set_test_delay`)
waits at each batch.

**Boundaries of sketch profiles.** `extract_contours` and
`terrain_volume` take `"profiles": [{"sketch", "region"}]` (as Extrude's)
instead of a `boundary` polygon (`give the boundary as points or as
sketch profiles, not both`):

```json
{"query":"terrain_volume","name":"Survey","cell":500,
 "profiles":[{"sketch":"F4","region":"r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}]}
```

Each profile's loops go through its sketch's frame and its component's
first placement into the design and are seen from above (Z left out),
curves followed within a twentieth of the cell. A cell is inside when its
middle lies in a profile, inside its outer loop and outside its holes;
several profiles add up. Refused in words: a sketch that is not in the
design or no sketch, a profile its sketch no longer has (or a sketch
suppressed or after the marker: `the boundary's sketch profile is not
found: …`), a profile that `encloses no area seen from above` (on an
upright plane), one with a periodic spline (`the boundary's profile has
a closed spline, which a boundary does not take: …`). The other refusals
are the polygon's.

**Files no design needs.** Every copy of a cloud's `data` record (in the
design, its undo steps, a job's copy) holds its point data file in the
process; while held, the file in the point data folder is open with a
shared lock. `point_cloud_store::sweep(recovery, grace)` removes the
files of the point data folder (`<id>.mcpoints`, unfinished
`<id>.mcpoints.partial`) that no process holds (an exclusive lock can be
taken), that no file of the recovery folder names (unsaved work an
autosave keeps for recovery), and that this process released or that
were last written `SWEEP_GRACE` (one hour) ago or more; a file beside a
design is never touched. The application sweeps at its start, after a
window's design is replaced or closed and at its end (`sweep_point_data`
of the bridge, its recovery folder given), logging `Point data swept: 1
file(s), 3.6 MB removed`. The rest of the process (the CLI, the MCP
server) leaves its released files to the application's next sweep, after
the grace time.

**Projects.** A project's recommended `.gitignore` lists `*.points/`, so
the point data folders beside its designs are not versioned or synced
(`Project::init` adds the missing line when a project is made or gets a
remote); the project's tree and
other files leave out folders named `*.points` in any project
(`core/vcs/src/projects/files.rs`, `is_point_data_folder`).

Tests: `core/model-tests/analysis/src/survey_large_file_tests.rs` (a
generated coloured PLY of 10 million points, larger than the test's cap of
128 MiB, inserted with Most Points 500000 and with All Points while the
test thread's memory stays under the cap, every valid point and colour
read back; `survey_acceptance_of_a_large_file`, ignored, the one-off run
on about 10 GB under a memory limited job),
`survey_point_cloud_tests.rs` (Terrain Volume and Extract Contours inside
a ring profile, recomputed; the refusals; an unsaved full import swept, a
saved one keeping its copy beside the design, orphans swept unless recent,
named by an autosave or held), `point_cloud_tools/terrain.rs` (a boundary
with a hole and a second region), `core/vcs` `point_data_folders_stay_out_of_the_project`,
and `tools/ui-survey-point-clouds-test.sh`.


## Survey point clouds

**`terrain_volume`** `{"name", "cell", "datum"?, "boundary"?}` (a query,
a model job for MCP): over the cells whose middle is inside the boundary
(every cell with a height without one), `above_mm3` (cut: heights above
the datum times the cell's area), `below_mm3` (fill), `net_mm3`,
`area_mm2`, `cells`, `empty_cells` (inside the boundary without a height,
left out), `filled_cells`, `low_mm`, `high_mm`, `points`. The grid keeps
the whole cloud's cells (from its box's lowest corner) whatever the
boundary. Exact for a ground flat within each cell; the cell is the
analysis' resolution, independent of the display sample. Refusals: a cell
that is not more than zero, a boundary of fewer than three points or one
that misses the cloud (`the boundary does not meet the point cloud`, `no
cell inside the boundary has points: …`).
