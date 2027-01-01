{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "thread_chamfer",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/thread_chamfer.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/thread_chamfer.json)

Queries

## Upstream example (not replay-verified)

```json
{
  "designation": "M6x1",
  "query": "thread_chamfer",
  "standard": "iso_metric"
}
```

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `thread_chamfer` | `designation`, `standard` (`iso_metric` when left out), `internal` (false when left out); for `custom` `major` and `pitch` instead of `designation`, and optionally the `diameters` of [a profile of its own](holes-machine-elements.md#a-custom-threads-own-profile-diameters) | the size's default end chamfer ([thread](holes-machine-elements.md#thread)): `diameter` (mm, from the size table), `angle` (45, degrees to the axis) |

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

#### Feature definitions > thread > Custom threads with a basis, a designation and a class

Queries: `thread_sizes`' `custom` entry lists `bases`, each with `basis`,
`title` (the standard's), `classes_external`, `classes_internal` and
`designation_prefix` (`M`, `Tr`; null where the panels' Use Suggested
Designation offers none: `ThreadBasis::suggested_designation` writes
`<prefix><major>x<pitch>` in millimetres with up to four decimals).
`thread_chamfer` and `thread_undercut` take a custom thread's `basis`
beside its `major` and `pitch` (ISO metric when left out).

## A custom thread's own profile diameters

**The `thread_chamfer` query** takes the optional `diameters` (`major`,
`minor` and `pitch`, mm) for `custom`: the default chamfer goes past that
profile's root.
