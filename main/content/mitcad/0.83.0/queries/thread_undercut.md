{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "thread_undercut",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/thread_undercut.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/thread_undercut.json)

Thread undercuts from public tables

## Native reference text

Thread undercuts from public tables

| Query | Fields | Result |
|---|---|---|
| `thread_undercut` | `designation`, `standard` (`iso_metric` when left out), `internal` (false when left out), `form` (`normal` when left out); for `custom` `major` and `pitch` instead of `designation` | the size's undercut from the tables: `width`, `diameter`, `radius`, `clear_width` (g1 min, mm) and `angle` (30, degrees to the axis); refused for a pitch or form the tables have no row for |

## Thread undercuts from public tables

The `thread_undercut` query gives a size's row for the panels:

| Query | Fields | Result |
|---|---|---|
| `thread_undercut` | `designation`, `standard` (`iso_metric` when left out), `internal` (false when left out), `form` (`normal` when left out); for `custom` `major` and `pitch` instead of `designation` | the size's undercut from the tables: `width`, `diameter`, `radius`, `clear_width` (g1 min, mm) and `angle` (30, degrees to the axis); refused for a pitch or form the tables have no row for |
