{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "drafting_blocks",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/drafting_blocks.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/drafting_blocks.json)

2D drafting \> \`drafting\_blocks\`

## Native reference text

### `drafting_blocks`

```json
{"query": "drafting_blocks", "drawing": "D1"}
```

- Each block (anonymous ones, such as dimensions' blocks, with
  `"anonymous": true`): `name`, `handle`, `base`, `description`,
  `entities` (how many), `attributes` (`tag`, `prompt`, `default`,
  `invisible`, `constant`), `values` (how many values its references
  carry), `blocks` (the names of the blocks it holds references of),
  `xref`, `insertable` (offered by Insert's chooser: neither anonymous
  nor an external reference's); `editing`: the block edited in place (`block`, `name`,
  `reference`, `working`), or null.

Code: `core/drafting/src/blocks.rs` (`blocks/place.rs`: an entity
placed by a reference), `core/drafting/src/command/block_cmds.rs`, the
renderer's references in `core/drafting/src/render.rs`, the snaps in
`core/drafting/src/snap/points.rs`, `core/model-api/src/drafting_blocks.rs`.
Tests: `core/drafting/src/blocks/tests.rs` (10 000 references of one
definition that all follow its change, attributes, explode with by-block
properties and arrays, mirrored placement, nested blocks and their
cycles, the edit in place through a scaled and turned reference saved
and read back, the renderer, the snaps, the command line),
`core/model-tests/api/src/drafting_blocks_4747_tests.rs`, and the UI
tests of `tools/ui-scripts/drafting-blocks.mitcad-ui`
(`tools/ui-drafting-blocks-test.sh`, `app.ui-windows-drafting-blocks`,
`app.ui-macos-drafting-blocks`).


### 2D drafting > `drafting_edit_xref`

Opens the external reference `reference` (or the last of `nested` under
it) for editing in place, one undo step. With `base` (file IO) its file
is checked first as above and the file's handles are paired with the
working set; without it (as MCP opens it) nothing is read and the file
is checked when it is saved. `unsaved`: drawing files open in the app
with changes not saved. Result: `drawing`, `editing` (`block`, `name`,
`path`, `reference`, `working`). `drafting_xrefs` and `drafting_blocks`
(`editing.xref`, the path) give a running reference edit.

## 2D drafting: a block from a list or a file

The blocks offered are the named ones: neither anonymous (a dimension's,
a hatch's), nor an external reference, nor one an external reference
brought (`<reference>|<name>`). `drafting_blocks` marks them in the
drawing with `"insertable": true`.
