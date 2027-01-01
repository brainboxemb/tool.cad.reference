{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "end_ports",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/end_ports.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/end_ports.json)

Flex items \> Flex commands and queries

## Upstream example (not replay-verified)

```json
{
  "feature": "F7",
  "query": "end_ports"
}
```

## Native reference text

Flex items > Flex commands and queries

| Query | Fields | Result |
|---|---|---|
| `end_ports` | `feature` (optional: only that Pipe's or Flex item's), `body` (optional: only the ports of that body, the one under the pointer; only its faces are looked at), `occurrence` (optional: the path the ports' component was picked at, as a node's `on`), `context` (optional, with `occurrence`: the path `component` is seen at; its first when left out), `component` (optional, with `occurrence`: the component of the item that will use the ports, uid or name; the active one when left out) | [End ports](#end-ports) |

## Flex items

A Flex item is a flexible item laid through the model: a wire, a cable,
a hose, a flat cable, a strip, a belt. It is a feature type of its own,
`flex`, with its own commands (`flex.*`) and queries (`flex`,
`flex_items`, `end_ports`, `flex_types`). What is stored is the item (its
type's data), the nodes and the options; the **route** between the nodes
is derived on every evaluation: the shortest one that passes through no
body and stays within the item's bend radius, along the surfaces the
nodes lie on. A route with problems still makes the solid, with warnings
whose places show where. Code: `core/model-base/src/flex.rs` (the stored
type and the kernel's inputs and results),
`core/model/src/features/flex.rs` (the feature),
`core/model/src/document/flex.rs` (its results and edits),
`core/model-api/src/flex.rs` (commands and queries),
`core/model/src/flex_library.rs` (the library of types),
`geometry/include/mitcad/geometry/flex.hpp` (routing, the solid, end
ports).

### Flex items > End ports

The ends of a Pipe and of a Flex item are **end ports**: where another
item begins or ends. A port is the feature's cap face (`F5:start`,
`F5:end`) in the body that holds it (the pipe's own, or the body it was
joined to). The `end_ports` query lists them:

```json
[{"feature": "F5", "name": "Pipe1", "kind": "pipe", "end": "end",
  "ref": {"body": "F5.b0", "face": "F5:end"},
  "position": [40, 0, 0], "direction": [1, 0, 0], "x_axis": [0, 1, 0],
  "size": [8, 8]}, …]
```
