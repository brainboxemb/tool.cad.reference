{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "drafting_dim_styles",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/drafting_dim_styles.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/drafting_dim_styles.json)

2D drafting \> \`drafting\_dim\_styles\`

## Native reference text

### `drafting_dim_styles`

```json
{"query": "drafting_dim_styles", "drawing": "D1"}
```

- `styles` (`Standard` first, then by name): `handle`, `name`,
  `variables`: every variable above by its DXF name with the value the
  style's dimensions are drawn with (its default where the style has
  none of its own): a number, DIMPOST's text, DIMDSEP's character.
- `current`: the current style's name. A drawing without drafting shows
  a new one's `Standard`.

Code: `core/drafting/src/dimension/style_edit.rs`,
`core/drafting/src/dimension/style.rs` (`VARIABLES`),
`core/drafting/src/command/dim_cmds.rs` (Dimension Style),
`core/model-api/src/drafting_dim_styles.rs`,
`core/mcp/src/schemas/drafting_dim_styles.rs`. Tests:
`core/drafting/src/dimension/style_edit_tests.rs` (a style's variable
redrawing its dimensions but one with an override, a file's block
dropped, refusals, the tolerance and limit texts, the style through
DXF), `core/drafting/src/command/dim_cmds_tests.rs`
(`dimension_style_sets_a_variable_of_the_current_style`),
`core/model-drawing/src/annotate_drafting_tests.rs` (a toleranced linear
dimension laid out with its stacked parts),
`core/model-tests/api/src/drafting_dim_style_5031_tests.rs`.


### 2D drafting > `drafting_edit_dim_style`

- One undo step, `Edit dimension style Standard of Drawing1`. Answer:
  `drawing`, `style` (its handle), `name`, `variables` (as
  `drafting_dim_styles` gives them), `redrawn` (how many dimensions lost
  their file's block).
