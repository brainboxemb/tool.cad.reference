{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_text_styles",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_text_styles.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_text_styles.json)

2D drafting \> Texts, multileaders, tables and text styles \> \`drafting\_text\_styles\`

## Native reference text

#### `drafting_text_styles`

```json
{"query": "drafting_text_styles", "drawing": "D1"}
```

- `styles` (`Standard` first, then by name): `handle`, `name`, `font`,
  `font_kind` (`sheet`, `true_type`, `shape`, `named`), `big_font`,
  `height`, `width_factor`, `oblique`, `backwards`, `upside_down`.
- `current`: the current style's name.

Code: `core/drafting/src/text/` (codes, fonts, layout, styles),
`core/drafting/src/render/annotation.rs`,
`core/drafting/src/dxf/read/annotation.rs`,
`core/drafting/src/command/draw_text.rs`, `annotate.rs`,
`text_tools.rs`, `core/model-api/src/drafting_text.rs`. Tests:
`core/drafting/src/text/tests.rs`, `core/drafting/src/render/annotation_tests.rs`,
`core/drafting/src/dxf/annotation_tests.rs`, the commands' `*_tests.rs`,
`core/model-tests/api/src/drafting_text_4744_tests.rs`.
