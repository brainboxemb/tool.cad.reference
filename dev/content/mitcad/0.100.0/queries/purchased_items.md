{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "purchased_items",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/purchased_items.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/purchased_items.json)

Purchased items of a design

## Upstream example (not replay-verified)

```json
{
  "component": "C3",
  "query": "purchased_items"
}
```

## Native reference text

Purchased items of a design

| Query | Fields | Result |
|---|---|---|
| `purchased_items` | `component` (uid or name, optional) | the design's own items (`component` the root's uid), or with `component` those of a component made from a design with options (a library part or a linked design inserted with options, a BUILD part) as its options give them, or of a component inserted from a design without options or standing for a component of one (the items its design gave it, written with their values, `3` and `98 mm`); `component`, `items` in the order added: each `designation`, `quantity` and `length` as written (`length` null when it has none), `supplier`, `part_number`, `supplier_url`, `value` (`quantity`, `length` in mm or null) and `error` (why its expressions give nothing, or null; then `value` is null). Refused for another component (`… has no purchased items of its own: …`) |

## Purchased items of a design

- **A design inserted with options** lists its source design's items
  worked out with the values the component's options give its parameters.
  Made by one derived part that takes every body of the source (a
  library part or a BUILD part), it lists the items of the designs inside
  the source too, as the source's options give them, each times its
  component's placements in the source, one row per article: the
  `purchased_items` query gives them after the source's own items,
  written with their values (`16`, `98 mm`). One part of a library design
  of several parts lists the source's own items only, and a design linked
  with its components and options makes components of its own for the
  designs inside it, which list theirs.

- **The design file** keeps them in `purchased_items` (`designation`,
  `quantity`, `length` when it has one, `supplier`, `part_number`,
  `supplier_url` when set), left out when there are none. An item whose
  expressions the parameters do not work out loads. An exported script
  lists them among what its replay lacks. A component keeps the rows of
  the design it was inserted from in its `purchased`, left out when it has
  none.
