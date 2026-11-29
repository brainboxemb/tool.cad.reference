{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "property_search",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/property_search.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/property_search.json)

Properties

## Native reference text

Properties

| Query | Fields | Result |
|---|---|---|
| `property_search` | `text`: `Key` or `Set/Key`, with a comparison `=`, `!=`, `<`, `<=`, `>`, `>=` (numbers and dates in order, quantities in units: `Mass > 10 kg`) or `~` (contains), or without one (the key is there) | `matches`: every component, occurrence (with its inherited values) and body at the marker with a matching property, in that order: `level`, `owner`, `name`, `component`, `set`, `key`, `text`, `inherited`. Computed values only when the search names one |

## Bill of Materials kinds and the Sheet Metal list

Kind is usable wherever properties are: a `parts_list` query's
`properties` column (`Kind`), a drawing parts list's column (`Kind`,
sortable as any column), `property_search` (`Kind = Sheet metal`).
