{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "drafting_scales",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/drafting_scales.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/drafting_scales.json)

2D drafting \> \`drafting\_scales\`

## Native reference text

### `drafting_scales`

```json
{"query": "drafting_scales", "drawing": "D1"}
```

- `scales` (the list: `name`, `paper`, `drawing`, `factor`), `current`
  (the current annotation scale, the same fields), `own_list` (the
  drawing has a list of its own).

Code: `core/drafting/src/annotation.rs` (the scales, the
representations and the `Annotate` trait each annotative kind
implements), `core/drafting/src/annotation/dxf.rs` (reading),
`core/drafting/src/command/annotation_cmds.rs`,
`core/model-api/src/drafting_annotation.rs`. Tests:
`core/drafting/src/annotation/tests.rs`,
`core/model-tests/api/src/drafting_annotation_4901_tests.rs` (viewports
at 1:50 and 1:5 showing a DXF file's text at the same paper size), the
UI test `tools/ui-scripts/drafting-annotation-scaling.mitcad-ui` on
Linux, Windows and macOS.


### 2D drafting > `drafting_annotation_scale`

- Sets `$CANNOSCALE` to a scale of the list, by name or ratio; refused
  for one the list lacks. One undo step. Answer: `drawing`, `scales`,
  `current`, `own_list` (as `drafting_scales`).
