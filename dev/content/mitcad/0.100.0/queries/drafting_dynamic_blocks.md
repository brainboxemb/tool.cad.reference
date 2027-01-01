{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_dynamic_blocks",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_dynamic_blocks.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_dynamic_blocks.json)

2D drafting \> Dynamic blocks and external references \> \`drafting\_dynamic\_blocks\`

## Native reference text

#### `drafting_dynamic_blocks`

```json
{"query": "drafting_dynamic_blocks", "drawing": "D1", "references": ["2A0"]}
```

- `blocks`: each dynamic block (its block record's extension dictionary
  has `ACAD_ENHANCEDBLOCK`, an `ACAD_EVALUATION_GRAPH`): `block`, `name`
  (its `AcDbDynamicBlockTrueName`, else the block's), `guid`, `graph`,
  `read` (false: the nodes known by class only, for a DXF file or a
  drawing before R2010, whose layout no sample shows), `nodes` (the
  graph's, in its order: `handle`, `class`, `kind` `parameter`, `action`,
  `grip` or `other` by the class's ending, `name` (the first string),
  `strings`, the block's `entities` and the graph's other `nodes` it
  names), `visibility` (its visibility parameter: `node`, `name`,
  `label`, `description`, the `entities` it governs and its `states`,
  each with its `name`, `entities` and `nodes`), `parameters` and
  `actions` (those decoded: "Dynamic block
  values"), `kept` (the classes whose own data stays as stored, with
  counts).
- `references` (in the model space, or `sheet`'s paper space): for each
  handle given that is a dynamic block's reference, `reference`, `block`
  (the dynamic block), `name`, `representation` (the anonymous `*U`
  block it shows it as, tagged `AcDbBlockRepBTag`),
  `visibility_state` (from its `AcDbBlockRepresentation` records) and
  `values`.

What is read is listed in `core/drafting/README.md` ("Dynamic blocks").
The query looks at the drawing's objects, never at every entity.


### 2D drafting: a long multiline text panned > 2D drafting: a dynamic block's unread parameters

Adds to "Dynamic block values":
`drafting_set_dynamic_value` (and **Dynamic Value**, Grip Edit) naming a
parameter node the block holds but MitCad does not decode (by its name,
any case) refuses it by that name instead of as a parameter the block
has not, nothing changed: an aligned, linear, angular, radial or
diametric constraint parameter as
`The block's constraints drive “D1” in a form MitCad does not read: it is not set.`,
any other (a rotation, point, polar or array parameter, a node whose
data did not read in its layout) as
`MitCad does not read the block's parameter “Turn”: it is not set.`
A name no node has is refused as before
(`The block has no parameter “Depth”.`). `drafting_dynamic_blocks`
still lists such nodes in `nodes` and counts their classes in `kept`.
