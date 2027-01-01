{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_mtext_format",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_mtext_format.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_mtext_format.json)

2D drafting \> Rich multiline texts \> \`drafting\_mtext\_format\`

## Native reference text

#### `drafting_mtext_format`

```json
{"query": "drafting_mtext_format", "text": "{\\pxi-3,l3,t3;1.^IOne\n2.^ITwo}\n\\S1#2;"}
```

A multiline text's codes (as a command asks them: a line break a new
paragraph) as the editor's paragraphs: `{"paragraphs": [...]}`, each
with `spans` and, where set, `align` (`left`, `center`, `right`),
`first`, `left`, `right`, `before`, `after` (in heights of the text),
`tabs` (`at`, `kind`: `left`, `center`, `right`, `decimal`), `spacing`
(`style`, `factor`) and `column_break`. A span has `text` (a tab as a
tab, a backslash and braces as their codes, a stack as its parts and
separator) and, where set, `font`, `bold`, `italic`, `height` (over the
text's), `absolute_height`, `width_factor`, `oblique` (radians),
`tracking`, `color` with `rgb` (`#rrggbb`, for showing), `underline`,
`overline`, `strike`, `valign` and `stack` (`top`, `bottom`, `kind`:
`bar`, `diagonal`, `tolerance`). It reads no drawing.
