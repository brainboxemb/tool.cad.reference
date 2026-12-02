{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "thread_chamfer",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/thread_chamfer.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/thread_chamfer.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `thread_chamfer` | `designation`, `standard` (`iso_metric` when left out), `internal` (false when left out); for `custom` (mitcad#893) `major` and `pitch` instead of `designation` | the size's default end chamfer ([thread](#thread), mitcad#304): `diameter` (mm, from the size table), `angle` (45, degrees to the axis) |

### Feature definitions > thread

- `chamfer_diameter`: the cone's diameter at the end. When left out it
  follows the size (a size change changes it; the `thread_chamfer` query
  gives it): an external thread's minor diameter less P/10, an internal
  thread's major diameter plus P/10 (from the size table), and further in
  (out) when a modelled thread's root lies beyond that (a class's minor
  diameter, a radial clearance), so that no groove reaches the end's
  plane. A diameter that leaves the cone outside the thread (an external
  one not smaller than the face and the crest, an internal one not larger
  than the bore and the crest), or chamfers deeper than the thread is
  long, fail the feature. Only with `chamfer`.
