{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "physical_decimals",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/physical_decimals.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/physical_decimals.json)

Properties \> Property value formats

## Upstream example (not replay-verified)

```json
{
  "query": "physical_decimals"
}
```

## Native reference text

Properties > Property value formats

| Query | Fields | Result |
|---|---|---|
| `physical_decimals` | none | `decimals`: the number of decimals of masses, areas and volumes, or `null` for the automatic texts; `thousands_separator` |

### Properties > Property value formats

| Command | Fields | Result |
|---|---|---|
| `set_physical_decimals` | `decimals`: 0 to 6, or `null` (left out) for the automatic texts | `{"decimals"}`; undo step `Physical Properties Precision` (nothing to recompute), none when nothing changes; more than 6 refused (`masses, areas and volumes are shown with 0 to 6 decimals, not 7`) |
| `set_thousands_separator` | `on`: `true` or `false` | `{"decimals", "thousands_separator"}` as the `physical_decimals` query; undo step `Thousands Separator` (nothing to recompute), none when nothing changes |

**Decimals of physical quantities.** A design keeps how many decimals
masses, areas and volumes are shown with: 0 to 6, or none for the
automatic texts (a new design's, and a file without the field). It is
saved with the design (file field `physical_decimals`, left out for the
automatic texts), so everyone who opens the design, and its exported
drawings, read the same texts.
