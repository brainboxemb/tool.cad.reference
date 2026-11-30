{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "cache",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/cache.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/cache.json)

Caches \> Memory cache and diagnostics

## Native reference text

Caches > Memory cache and diagnostics

| Command / query | Fields | Result |
|---|---|---|
| `cache` query | `disk` (default false: also read what the store's files hold) | `memory`: `bytes`, `budget` (null for none), `used` (bytes / budget), `results`, `features`, `lookups`, `hits`, `misses`, `restored` (from the store), `evicted`, `evicted_bytes`, `by_feature` (`uid`, `name`, `type`, `results`, `bytes`; the largest first), `by_type` (`type`, `features`, `results`, `bytes`); `store` (null without one): `dir`, `build_id` and what the stores of this process did: `lookups`, `hits`, `misses`, `damaged`, `other_build`, `read_bytes`, `read_ms`, `writes`, `write_bytes`, `write_ms`, `write_errors`, and with `disk` its `disk`: `files`, `bytes`, `other_builds` {`files`, `bytes`}, `damaged`, `by_document` (`document`, `features`, `results`, `bytes`), `by_feature` (`document`, `uid`, `name`, `type`, `results`, `bytes`), `by_type`, the largest first; `last_recompute`: `evaluated`, `restored`, `cached`, `evaluate_ms`, `restore_ms`, `features` in timeline order (`uid`, `name`, `type`, `source`: `evaluated`, `store`, `cache`, `suppressed` or `rolled_back`; `ms`: how long it took now; `evaluated_ms`: how long its evaluation took) |

## Queries

Other queries: [analysis](#analysis-queries), [components](#component-commands-and-queries),
`dxf_info` ([DXF](#dxf-into-sketches)), `cache` ([Caches](commands-2.md#caches)),
`tangent_chains` ([Tangent chains](commands-2.md#tangent-chains)), `measurements` and
`annotations`
([Measurement objects](commands-2.md#measurement-objects), [Annotations](commands-2.md#annotations)).

### Caches > Memory cache and diagnostics

The bridge's `query` adds to the `cache` answer `process`: `resident`,
`peak_resident` and `heap` bytes (`geometry::process_memory`, OCCT's
`OSD_MemInfo`). `mitcad-cli info <file> --diagnostics` prints it
(`Cache: {...}`, with `disk`). Tests: `core/model-tests/api/src/cache_tests.rs`,
ctest `cli.store_diagnostics`.
