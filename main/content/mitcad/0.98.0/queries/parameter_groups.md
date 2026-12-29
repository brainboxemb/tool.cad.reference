{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "parameter_groups",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/parameter_groups.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/parameter_groups.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `parameter_groups` | | `groups`: every group of user parameters, a parent before its subgroups, in the order they were made: `path`, `name` (its own), `parent` (`""` at the top), `parameters` (the names in it, not in its subgroups), its form fields ([Parameter groups](parameters.md#parameter-groups)); `order`: the top level's |

# Parameters, configurations and properties

The commands that add, change, rename and delete parameters and their
groups (`add_parameter`, `set_parameter`, `add_parameter_group`, …) and
the `parameters`, `parameter_groups`, `form` and `evaluate` queries are in
[Timeline and parameters](core.md#timeline-and-parameters) and
[Values](core.md#values); this file describes what their fields mean
(limits, allowed values, text parameters, groups) and the commands and
queries of tables, configurations, component options and properties.

### Parameters > Parameter groups

User parameters can be put in groups, so that a design with many of them
lists them by what they belong to (`Table`, `Cabinet`, `Material`). A
group is organization only, like a comment: no value, expression or
feature changes with it, and no group command recomputes. The commands
(`add_parameter_group`, `rename_parameter_group`,
`delete_parameter_group`, `set_parameter_group`) and the
`parameter_groups` query are in [Timeline and
parameters](core.md#timeline-and-parameters).

- **Queries.** The `parameters` query gives a grouped parameter's `group`
  (none for an ungrouped one); the `parameter_groups` query lists every
  group with its `path`, its own `name`, its `parent` and the `parameters`
  in it, a parent before its subgroups, in the order the groups were made.

- **The design file.** A grouped user parameter is saved with
  `"group": "Cabinet/Doors"`, and the top-level `parameter_groups` lists
  every group's path (also of a group that holds no parameter) in order. A
  file without them opens with every parameter ungrouped. Comparing two
  designs reports a parameter whose group changed (`group`).

## The user parameters of a linked skeleton

- **`group`** is the linked component's name, with the group the parameter
  has in its design below it. It is shown, not one of the design's own
  groups: `parameter_groups` does not list it.
