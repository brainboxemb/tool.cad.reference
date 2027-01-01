{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "selection_sets",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/selection_sets.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/selection_sets.json)

Selection sets

## Native reference text

Selection sets

| Query | Fields | Result |
|---|---|---|
| `selection_sets` | | every set in the order added: `name`, `members`: each with `kind` (`body`, `component`, `feature`), its reference (`body` or `feature`), `occurrence` (the path, `""` in the root), `path_name` (`Arm:1/Pin:2`, when placed by an occurrence), `component` (the component it is in), `name` (its current name: the body's, the feature's, the occurrence's), `type` (a feature's type: `sketch`, `extrude`, `joint`, …), `exists` (its item is in the design) and `active` (false for a feature suppressed or after the timeline marker, and a body that is not at the marker) |

## Selection sets

- **The design file** keeps the sets in `selection_sets` (`name`,
  `members` as above, with uids), left out when there are none; a member
  whose item the file does not have is left out when the design is read,
  a name listed twice is refused.
