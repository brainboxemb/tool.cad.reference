{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flex_items",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/flex_items.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/flex_items.json)

Flex items \> Flex commands and queries

## Native reference text

Flex items > Flex commands and queries

| Query | Fields | Result |
|---|---|---|
| `flex_items` | | every Flex item before the timeline marker, in timeline order: `{"uid", "name", "item" (its name), "type" (its origin's id, when it has one), "body", "length", "length_parameter" (the name of the parameter that holds it), "mass" (grams, when the item has a mass per length: the length in metres times the grams per metre), "warnings" (how many)}`; the rows of a cut list. The `parts_list` query's row of an item's body has the item's name as its `designation`, and `flex` (the item's uid), `length` and `flex_type` (its origin's id) beside it; the body's computed properties have its `Length` |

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
