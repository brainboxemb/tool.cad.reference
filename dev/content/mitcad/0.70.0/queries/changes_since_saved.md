{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "changes_since_saved",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/changes_since_saved.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/changes_since_saved.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `changes_since_saved` | | `known` (the state last marked saved is on the undo or redo stack, or is this one), `steps`: oldest first, the labels of the undo steps made since (`Change d3`), or `Undo <label>` for those undone since, leaving out those that changed only the display state; empty when nothing else changed or not known (never saved, a step dropped by a new command after undo) |
