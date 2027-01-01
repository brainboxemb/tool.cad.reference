{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "printed_fit_parameters",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/printed_fit_parameters.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/printed_fit_parameters.json)

Printed fit parameters

## Native reference text

Printed fit parameters

| Query | Fields | Result |
|---|---|---|
| `printed_fit_parameters` | | the table above as an array, one entry per parameter: `name`, `field`, `features`, `value` (millimetres), `unit` and `comment`. It changes nothing in the document |

## Printed fit parameters

```json
{"query": "printed_fit_parameters"}
```

The panel's `evaluate` query can pass `"printed_fits":true` to evaluate
not-yet-created fit names against a temporary parameter copy. Without
that opt-in, unknown names remain errors. Definition-based `gear_values`,
`pulley_values` and `bearing_values` also understand these prospective
defaults; none of these queries changes the document.
