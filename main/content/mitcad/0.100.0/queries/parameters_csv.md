{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "parameters_csv",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/parameters_csv.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/parameters_csv.json)

Parameter commands and queries \> Parameters as CSV

## Native reference text

Parameter commands and queries > Parameters as CSV

| Query | Fields | Result |
|---|---|---|
| `parameters_csv` | `kinds` (optional: a list of `user`, `model`, `reference` and `linked`; only the parameters of these kinds, all when left out) | `csv`: MitCad's table of the parameters, `parameters`: the number of rows written; with `kinds` also `use_left_out`: how many of the written parameters use, in their expression or limits, a parameter the table leaves out |

### Parameter commands and queries > Parameters as CSV

To take the shared values of one design to another without the parameters
of its features, export the user parameters alone:

```json
{"query": "parameters_csv", "kinds": ["user"]}
```

The header, the columns and the rows are those of the whole table, so the
import reads the text as any other. A parameter counted in `use_left_out`
uses a name the other design may lack (the import then takes its `value`)
or have as its own parameter (the import then uses that one).
