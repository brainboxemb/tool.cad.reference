{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "parameter_groups",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/parameter_groups.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/parameter_groups.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `parameter_groups` | | `groups`: every group of user parameters, a parent before its subgroups, in the order they were made: `path`, `name` (its own), `parent` (`""` at the top), `parameters` (the names in it, not in its subgroups), its form fields ([Parameter groups](#parameter-groups-mitcad2180)); `order`: the top level's |

## Parameter groups

- **Queries.** The `parameters` query gives a grouped parameter's `group`
  (none for an ungrouped one); the `parameter_groups` query lists every group with
  its `path`, its own `name`, its `parent` and the `parameters` in it, a
  parent before its subgroups, in the order the groups were made.

- **The design file.** A grouped user parameter is saved with
  `"group": "Cabinet/Doors"`, and the top-level `parameter_groups` lists
  every group's path (also of a group that holds no parameter) in order. A
  design saved before groups has neither and opens with every parameter
  ungrouped. Comparing two designs reports a parameter whose group
  changed (`group`).
