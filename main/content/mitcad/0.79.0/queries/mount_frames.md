{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "mount_frames",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/mount_frames.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/mount_frames.json)

Mount frames

## Native reference text

Mount frames

| Query | Fields | Result |
|---|---|---|
| `mount_frames` | `occurrence` (a path from the active component; empty: its own) | `component`, `frames`: the mount frames at the marker of the component the path ends in and of those placed in it, each `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `feature`, `occurrence` (its path name), `path`, `frame` (`{origin, x_axis, y_axis, z_axis}` in the design) |

## Mount frames

`analysis_shape` with `{"shape": "mount_preview", ...}` and the same
fields gives the part's bodies where the placement puts them, in the
design's coordinates. `mount_frames` is class `model`, `mount_preview`
`file IO` (it reads the part as `insert_component` does).
