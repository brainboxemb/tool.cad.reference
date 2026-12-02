{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "purchased_items",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/purchased_items.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/purchased_items.json)

Purchased items of a design

## Native reference text

Purchased items of a design

| Query | Fields | Result |
|---|---|---|
| `purchased_items` | `component` (uid or name, optional) | the design's own items (`component` the root's uid), or with `component` those of a component made from a design with options (a library part or a linked design inserted with options, a BUILD part) as its options give them; `component`, `items` in the order added: each `designation`, `quantity` and `length` as written (`length` null when it has none), `supplier`, `part_number`, `supplier_url`, `value` (`quantity`, `length` in mm or null) and `error` (why its expressions give nothing, or null; then `value` is null). Refused for another component (`… has no purchased items of its own: …`) |

## Purchased items of a design

- **The design file** keeps them in `purchased_items` (`designation`,
  `quantity`, `length` when it has one, `supplier`, `part_number`,
  `supplier_url` when set), left out when there are none. An item whose
  expressions the parameters do not work out loads. An exported script
  lists them among what its replay lacks.
