{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_plot_setup",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_plot_setup.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_plot_setup.json)

2D drafting \> Plotting \> \`drafting\_plot\_setup\`

## Native reference text

#### `drafting_plot_setup`

```json
{"query": "drafting_plot_setup", "drawing": "D1", "sheet": 0}
```

- `sheet` (from 0): that sheet, else every sheet. Answer: `drawing`,
  `sheets` (each `sheet`, `settings` as `drafting_page_setup` answers
  them, `page`: the paper's `width` and `height` and the `scale` the
  sheet is plotted at), `page_setups` (the file's: `name`, `source`:
  `named` or `layout`, `device`, `paper`, `margins`, `style_table`,
  `plot_styles`, `lineweights`, `scale_lineweights`, `fit`,
  `quarter_turns`), `tables` (the drawing's own, then MitCad's), and
  `color_dependent` (the drawing's plot style mode).

Code: `core/drafting/src/plot.rs` (the pens), `core/drafting/src/plot/`
(`table.rs` reading tables, `setup.rs` page setups),
`core/drafting/src/render.rs` (`render_plot`),
`core/model-drawing/src/plot.rs` (a sheet's plot and its paper),
`core/model-drawing/src/pdf.rs` and `svg.rs` (`write_plotted`),
`core/model-api/src/drafting_plot.rs`. Tests:
`core/drafting/src/plot/tests.rs`, `core/model-drawing/src/plot_tests.rs`
(two viewports at different scales with a frozen layer compared as
pictures, dashes with `$PSLTSCALE` on and off, points, annotative text,
dimension and hatch at one paper size in 1:50 and 1:5 viewports, plot
styles and paper), `core/model-tests/api/src/drafting_plot_4749_tests.rs`.


#### 2D drafting > Plotting > `drafting_plot_style_table`

- `path`: a `.ctb` or `.stb` file, compressed as written by other
  programs or as plain text, loaded into the drawing (a table of its
  file name is replaced); refused in words for a file that cannot be
  read as one. `remove`: a table of the drawing's own taken out, by file
  name. One undo step. Answer: `drawing`, `loaded` (`name`, `kind`:
  `color` or `named`, `description`, `styles`, `builtin`), `removed`,
  `tables` (as `drafting_plot_setup`).
