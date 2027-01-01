{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_mtext_codes",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_mtext_codes.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_mtext_codes.json)

2D drafting \> Rich multiline texts \> \`drafting\_mtext\_codes\`

## Native reference text

#### `drafting_mtext_codes`

```json
{"query": "drafting_mtext_codes", "paragraphs": [
  {"spans": [{"text": "Plain "}, {"text": "bold", "bold": true, "font": "Arial"}],
   "align": "center"}]}
```

Such paragraphs as codes again: `{"text": "{\\pxqc;Plain
{\\fArial|b1|i0;bold}}"}`: each paragraph after `\P` (`\N` when it
starts a column), its properties in braces of its own, each span's
format in braces of its own; a span's text as typed (codes typed stay
codes), a tab as `^I`.

Code: `core/drafting/src/text/codes.rs`, `text/paragraphs.rs`,
`text/frame.rs`, `text/rich.rs`, `core/drafting/src/dxf/read/mtext.rs`,
`core/drafting/src/dxf/write/mtext.rs`,
`core/drafting/src/command/draw_text.rs`,
`core/drafting/src/properties.rs`,
`core/drafting/src/render/annotation.rs` (the mask),
`core/model-api/src/drafting_mtext.rs`. Tests:
`core/drafting/src/text/tests.rs` (`rich_layout`),
`core/drafting/src/text/rich_tests.rs`,
`core/drafting/src/dxf/mtext_tests.rs`,
`core/drafting/src/render/mask_tests.rs`,
`core/drafting/src/command/draw_text_tests.rs`,
`core/drafting/src/properties/tests.rs`,
`core/model-tests/api/src/drafting_mtext_5222_tests.rs`.
