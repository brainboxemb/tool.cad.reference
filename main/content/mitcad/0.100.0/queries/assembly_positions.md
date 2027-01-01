{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "assembly_positions",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/assembly_positions.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/assembly_positions.json)

Assembly poses and positions \> Positions of an assembly

## Native reference text

Assembly poses and positions > Positions of an assembly

| Query | Fields | Result |
|---|---|---|
| `assembly_positions` | | `{"positions": […]}`: every Position in its order, each as a command gives it |

### Assembly poses and positions > Positions of an assembly

- **File:** `assembly_positions` (`id`, `name`, `joints`: `{"joint",
  "motion", "value"}`, `parameters`: `{"name", "value"}` or `{"name",
  "text"}`), left out without Positions.

#### Assembly poses and positions > Positions of an assembly > Positions with flexible occurrences

- **Kept as:** a `joints` entry with `occurrence` (the flexible
  occurrence's uid) and, in the answers and the `assembly_positions`
  query, `occurrence_name` (`Hinge:1`). In the file: `{"joint", "motion",
  "value", "occurrence"}`; an entry without `occurrence` is a joint's
  own value.
