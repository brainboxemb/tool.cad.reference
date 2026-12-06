{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "physical_decimals",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/physical_decimals.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/physical_decimals.json)

Decimals of physical properties

## Native reference text

Decimals of physical properties

| Query | Fields | Result |
|---|---|---|
| `physical_decimals` | none | `{"decimals"}`: the number of decimals, or `null` for the automatic texts |

## Decimals of physical properties

A design keeps how many decimals masses, areas and volumes are shown
with: 0 to 6, or none for the automatic texts (designs saved before, and
new designs). It is saved with the design (file field
`physical_decimals`, left out for the automatic texts), so everyone who
opens the design, and its exported drawings, read the same texts. Code:
`core/model/src/document/physical_decimals.rs`,
`core/model-api/src/physical_decimals.rs`.
