{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "mass_overrides",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/mass_overrides.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/mass_overrides.json)

Mass property overrides

## Native reference text

Mass property overrides

| Query | Fields | Result |
|---|---|---|
| `mass_overrides` | | `overrides`: `[{"target", "stored"}]`, bodies first, then bodies at a placement, components and occurrences |

## Mass property overrides

- **Kept.** Saved with the design (`mass_overrides`, see
  `core/model/src/file/mod.rs`), undone and redone, untouched by edits of
  the geometry and the materials; an override goes with its body's
  feature, its component or its occurrence. Restore takes the current
  geometry and material.
