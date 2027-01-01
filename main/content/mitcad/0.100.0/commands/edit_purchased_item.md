{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_purchased_item",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_purchased_item.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_purchased_item.json)

Purchased items of a design

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_purchased_item.json)

## Native command JSON Schema

Changes a purchased item of the design; what is left out stays. One undo step that recomputes nothing. Result: the item as add\_purchased\_item gives it. Its reference: model\_reference \{"command": "edit\_purchased\_item"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_purchased_item" ` | Yes |  |  |
| ` designation ` | ` string ` | Yes | The item |  |
| ` length ` | ` string \| number ` | No | Its new length; the empty text removes it: an expression of the design's parameters ("Cells \* 4", "if(Magnets; 8; 0)", "Width - 2 mm") or a number |  |
| ` new_designation ` | ` string ` | No | Its new designation |  |
| ` part_number ` | ` string ` | No | The supplier's article number |  |
| ` quantity ` | ` string \| number ` | No | Its new quantity: an expression of the design's parameters ("Cells \* 4", "if(Magnets; 8; 0)", "Width - 2 mm") or a number |  |
| ` supplier ` | ` string ` | No | Who sells it |  |
| ` supplier_url ` | ` string ` | No | Its product page |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_purchased_item",
    "designation": "Magnet 6x2",
    "quantity": "8"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a purchased item of the design; what is left out stays. One undo step that recomputes nothing. Result: the item as add_purchased_item gives it. Its reference: model_reference {\"command\": \"edit_purchased_item\"}.",
  "examples": [
    {
      "cmd": "edit_purchased_item",
      "designation": "Magnet 6x2",
      "quantity": "8"
    }
  ],
  "properties": {
    "cmd": {
      "const": "edit_purchased_item"
    },
    "designation": {
      "description": "The item",
      "type": "string"
    },
    "length": {
      "description": "Its new length; the empty text removes it: an expression of the design's parameters (\"Cells * 4\", \"if(Magnets; 8; 0)\", \"Width - 2 mm\") or a number",
      "type": [
        "string",
        "number"
      ]
    },
    "new_designation": {
      "description": "Its new designation",
      "type": "string"
    },
    "part_number": {
      "description": "The supplier's article number",
      "type": "string"
    },
    "quantity": {
      "description": "Its new quantity: an expression of the design's parameters (\"Cells * 4\", \"if(Magnets; 8; 0)\", \"Width - 2 mm\") or a number",
      "type": [
        "string",
        "number"
      ]
    },
    "supplier": {
      "description": "Who sells it",
      "type": "string"
    },
    "supplier_url": {
      "description": "Its product page",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "designation"
  ],
  "title": "edit_purchased_item",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Purchased items of a design

| Command | Fields | Effect |
|---|---|---|
| `edit_purchased_item` | `designation` (the item), any of `new_designation`, `quantity`, `length` (the empty text removes it), `supplier`, `part_number`, `supplier_url` | changes the item, what is left out stays; undo step `Edit Purchased Item Magnet 6x2` (none when nothing changes); refused as `add_purchased_item` is, and an item the design does not have (`the design has no purchased item Washer`); result the item |

## Purchased items of a design

Code: `core/model/src/document/purchased_items.rs` (`PurchasedItem`,
`PurchasedRow`, `Document::purchased_items_of`, `purchased_item_rows`,
`add_purchased_item`, `edit_purchased_item`, `remove_purchased_item`; the
renames and the delete refusal through `bindings.rs`),
`core/model-api/src/purchased_items.rs` (the commands and the query),
`core/model-api/src/bearings.rs` (`purchased_rows`, the parts list's
purchased rows) and `core/model-api/src/libraries.rs` (the views).
Inserted designs: `DocState::purchased_items_of`, `inserted_purchased_rows`
and `all_purchased_rows` (what an insert keeps), `ComponentDef::purchased`
(`core/model/src/assembly.rs`), kept by the inserts
(`document/components.rs`, `document/library_parts.rs`), the copies
(`document/copy.rs`), the links' reads (`document/link_updates.rs`,
`document/link_tree.rs`, `document/link_parts.rs`) and the design file
(`file/v2.rs`); the drawing parts lists' rows in
`core/model-api/src/drawing_tables.rs` (`shown_purchased`);
`DocState::nested_purchased_rows` (the designs inside a source taken
whole), `link_purchased_rows`, `stale_purchased_rows` and
`take_purchased_rows` (links without the rows, read on opening by
`document/link_updates.rs` and `document/library_parts.rs`),
`rows_as_items` (`document/save_component.rs`), the conversion
(`document/convert_derived.rs`) and the envelopes
(`document/envelope.rs`). Tests:
`core/model-tests/links/src/purchased_items_tests.rs` (a design with two
expression rows: the parts list's rows and quantities, a parameter change,
a quantity of 0 left out, the commands' refusals and undo, renames, a
used parameter not deleted, the design file; the design inserted from a
library with options: an option change, two placements doubling the rows),
`core/model-tests/links/src/purchased_inserted_tests.rs` (a design linked
and copied without options, a nested design, a drawing's parts list, each
with two placements doubling the rows),
`core/model-tests/links/src/purchased_cases_tests.rs` (a design with a
design inside it inserted from a library with options, an option change
and two placements; a copied design saved as a design and replaced by a
link; a library part converted to features; an occurrence shown by its
envelope in a component of its own; a linked design, a design linked with
its components and a library part saved without the rows, opened),
`core/model-tests/links/src/pasted_purchased_items_6740_tests.rs` (a linked
design and a library part with options pasted as new).
