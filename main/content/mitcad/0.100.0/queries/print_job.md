{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "print_job",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/print_job.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/print_job.json)

Print jobs: geometry only or a print project

## Native reference text

Print jobs: geometry only or a print project

| query | fields | answer |
|---|---|---|
| `print_job` | `bodies` (uid or name, in the list's order), `dialect` (the slicer), optional `materials` (the job's choices so far per body: a material id or `null`; bodies not listed take the design's material, their own or their component's, else `null`; unless every body is listed, a mixed list is made sendable: the bodies without a material take the first body's, so that the list shows what is sent), optional `choose` (`{"body", "material"}`: a choice in the list; without `body` it is Set to all), optional `occurrences` (per body the occurrences picked, as the export takes them; else those shown), optional `plates` (`true`: the design's print plates are sent, not `bodies`, below) | `delivery`, `status`, `bodies`, `common`, `printer`, `process`, `notes`, `left_out`, `settings_notice`, `capabilities`, and `refused` for a refused choice (below) |

## Print jobs: geometry only or a print project

The **`print_job`** query answers what a job sends, before Send:

| query | fields | answer |
|---|---|---|
| `print_job` | `bodies` (uid or name, in the list's order), `dialect` (the slicer), optional `materials` (the job's choices so far per body: a material id or `null`; bodies not listed take the design's material, their own or their component's, else `null`; unless every body is listed, a mixed list is made sendable: the bodies without a material take the first body's, so that the list shows what is sent), optional `choose` (`{"body", "material"}`: a choice in the list; without `body` it is Set to all), optional `occurrences` (per body the occurrences picked, as the export takes them; else those shown), optional `plates` (`true`: the design's print plates are sent, not `bodies`, below) | `delivery`, `status`, `bodies`, `common`, `printer`, `process`, `notes`, `left_out`, `settings_notice`, `capabilities`, and `refused` for a refused choice (below) |

```json
[{"query": "print_job", "bodies": ["Body1", "Body2"], "dialect": "bambu_studio"},
 {"query": "print_job", "bodies": ["Body1", "Body2"], "dialect": "bambu_studio",
  "choose": {"body": "Body1", "material": "pla"}}]
```

The export then takes the list as `"print_materials": {"Body1": "pla",
"Body2": "pla"}`.

Tests: `core/model/src/print_files/delivery.rs` (the list's rules, the
status, Cura's capabilities), `core/model-tests/print/src/print_send_tests.rs`
(geometry only for every slicer, what OrcaSlicer's file names as its
writer, a job's material making a project with the stand-in printer's
warning, the mixed job refused, the `print_job` query's rules, Cura's
subset, a plate sent as geometry, the query's delivery the same as the
export's for bodies, occurrences and plates),
`tools/ui-print-send-material-test.sh` (what the panel says of the
slicer's notice).
