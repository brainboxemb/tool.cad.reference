{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "print_overhangs",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/print_overhangs.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/print_overhangs.json)

Print analysis

## Native reference text

Print analysis

| Query | Fields | Result |
|---|---|---|
| `print_overhangs` | `bodies`, `down` ([x, y, z], any length) or `bed_face` (a face reference; not both; neither: the one body's print orientation when it is a direction, mitcad#2910, else [0, 0, −1]), `angle` (45), `deviation` (mm; the 3MF export's 0.03 when left out) | `down` (unit), `angle`, `bodies`: [{`body`, `name`, `area` (mm²), `overhang_area` (mm²), `share` (0 to 1), `triangles`: [[x, y, z, x, y, z, x, y, z], …]}], `overhang_area`, `area` and `share` of all of them |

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

## A body's print orientation

- **Where it is used**: wherever a print bed face lays a body on the bed,
  a direction does the same: the export `on_bed` (3MF, STL and OBJ; a
  piece turns so that the direction where its placement puts it points
  straight down, its lowest point on the bed; `bed.face` and an object's
  or choice's `face` are null for a direction, `body` names it), [Export
  by occurrences](commands-2.md#export-by-occurrences), [Print bed face
  chosen](commands-2.md#print-bed-face-chosen) (`bed_face` names the body
  and its placement, whichever it has), the [print plates](commands-2.md#print-plates)
  and `plate_layout`, print-shaped and print-bridged holes (away from the
  bed is against the direction), filament changes, the design review's
  `no-bed-face` and overhang checks, Save As Mesh's on-the-bed choice and
  Print Analysis' render overlay (`model_render`). Print Analysis takes it
  when it is given no bed face: `print_overhangs` without `down` and
  `bed_face`, and a kept print analysis whose `bed_face` is null, print
  along the direction (in design coordinates, where the body is analysed
  from) when the one analysed body with a usable print orientation has a
  direction, else along the design's −Z as before; a face is the
  analysis' own `bed_face`, which the application fills in from it.

## Print analysis

- **Cancellation:** run inside a model job (`Document::attach_job`, the
  job's `RecomputeMonitor`, [Progress and
  cancellation](#progress-and-cancellation)), `print_overhangs` and
  `print_thickness` check the job between bodies and the rays check it
  every 256 triangles; a cancelled one is rejected with `the computation
  was cancelled` and keeps nothing. Without a job (`mitcad-cli`) they run
  to the end.
