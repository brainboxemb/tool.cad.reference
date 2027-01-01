{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "changes_since_saved",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/changes_since_saved.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/changes_since_saved.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `changes_since_saved` | | `known` (the state last marked saved is on the undo or redo stack, or is this one), `steps`: oldest first, the labels of the undo steps made since (`Change d3`), or `Undo <label>` for those undone since, leaving out those that changed only what is isolated; empty when nothing else changed or not known (never saved, a step dropped by a new command after undo) |

### Commands > Undo, revisions and the saved state

- A design that only its opening changed (`Document::mark_opened`,
  `Document::only_opening_changed`: `mark_saved` with `names_replaced`)
  is `modified`, as its file has the old names. Nobody edited it, and
  opening the file again changes it the same way. An undo back to that
  state is so again, and `changes_since_saved` counts the steps from it.
