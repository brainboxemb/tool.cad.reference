{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "order_list",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/order_list.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/order_list.json)

Order lists

## Upstream example (not replay-verified)

```json
{
  "query": "order_list",
  "region": "FI",
  "supplier": "wurth"
}
```

## Native reference text

Order lists

| Query | Fields | Result |
|---|---|---|
| `order_list` | `supplier` (an id or a name of a supplier; left out: of `shops` the one that sells the most of the parts, else of all); `shops` (the ids of the suppliers bought from); `region` (`FI`: the articles and links of that region; left out: every article, no links); `packs` (`[{"part_number", "packs", "pieces"}]`: the packs to order of a supplier whose part numbers mean packs, below); `pack_suppliers` (ids or names of further suppliers whose part numbers mean packs, for one that MitCad's list does not have); `kind`, `bom_structure`, `view` as `parts_list` has them; `form` (the id of one of the answer's `forms`) and `file_name` (without a type; `order` when empty) | `supplier` (`id`, `name`, `parts`: how many of the parts it sells, `numbers_are_packs`; null when no supplier sells any), `region`, `suppliers` (those to choose from, the most parts first), `lines`, `unresolved`, `left_out`, `totals` (`lines`, `pieces`, `unresolved`, `left_out`), `forms` (`id`, `name`, `extension`), with `form` also `files` (`name`, `text`) |

## Order lists

```json
[{"query": "order_list", "supplier": "wurth", "region": "FI"},
 {"cmd": "set_property", "owner": "C5", "set": "Order Articles", "key": "wurth", "value": "0096 6 20"},
 {"query": "order_list", "supplier": "Acme", "pack_suppliers": ["Acme"],
  "packs": [{"part_number": "R-4", "packs": 3, "pieces": 25}]}]
```

A supplier that sells none of the parts and names none of them, a region
that is no code and a form the supplier does not have are refused in
words.

**Rows of several designs.** `parts_list` with `order` (true) adds
`order_parts` to each row: the parts it stands for with their quantities
in the whole design, their articles and choices, whatever the view and
`group_identical`. The library command `order_list` (`library_command`)
takes such `rows`, each with its `design` (a name) and `design_path` when
they come from several designs, with `supplier`, `shops`, `region`,
`packs`, `pack_suppliers`, `form` and `file_name`, and answers as the
query; a `choice` then has its `design_path`, and `parts` and `unresolved` their `design`. The Bill of
Materials window makes its list this way from the rows it shows.

Code: `core/model-leaves/src/order_list.rs` (`order_list`, `GivenPacks`,
`upload_files`), `core/model-commands/src/document/order_parts.rs`
(`Document::order_part`), `core/model-api/src/order_list.rs`,
`core/vcs/src/library/api.rs`. Tests: `core/model-leaves/src/order_list.rs` (the
rules, the packs, the files split by a test form's line limit),
`core/model-tests/links/src/order_list_6166_tests.rs` (the query on a
design), `core/vcs/src/tests/library_rows.rs`
(`an_order_list_sums_the_rows_of_several_designs`,
`an_order_list_by_packs_waits_for_the_packs`), the app.unit test
`orderListTests` and the UI test `tools/ui-order-list-test.sh`.
