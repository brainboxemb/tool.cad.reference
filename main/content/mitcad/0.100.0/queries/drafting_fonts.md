{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_fonts",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_fonts.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_fonts.json)

2D drafting \> Shape fonts and their substitution \> \`drafting\_fonts\`

## Native reference text

#### `drafting_fonts`

```json
{"query": "drafting_fonts", "drawing": "D1"}
```

- Each shape font the drawing's text styles name (fonts and big fonts)
  and each shape file of its style table, once per file and role, in
  `fonts`: `font` (as the first style naming it gives it), `file_name`
  (its file name in lower case), `role` (`text`, `big` or `shapes`), `by`
  (`found`, `map`, `table`, `default` or `missing`), `used` (the file
  drawn with, `MitCad Lines` for MitCad's own; null when missing), `file`
  (the file read; null for MitCad's own), `kind` (`shapes`, `unicode` or
  `big`), `substituted` (anything but `found`), `unreadable` (why a file
  of its name in the folders could not be read, when one could not) and
  `styles` (the text styles naming it).
- `substitutions`: the entries substituted; `substituted` their count,
  `missing` how many of them are missing; `folders`, `default`
  (`simplex.shx`), `builtin` (`MitCad Lines`), `codepage` (`$DWGCODEPAGE`)
  and `encoding` (`shift_jis`, `gbk`, `big5` or `euc_kr` for an Asian
  code page, which a big font's codes are read in; null otherwise).

Texts in a text style whose font is a shape font (`.shx`, or a name
without an extension the library has a shape font of) are measured and
drawn with `FontLibrary::shared().style_fonts(font, big_font, encoding)`
(the encoding the drawing's `$DWGCODEPAGE`): the text layout takes each
character's advance from `measure_text` (`text::ShapeMetrics`, so
alignment, fit and aligned texts and wrapping use the shape font's
widths), and the renderer draws each run with `shx::outline_text` as
lines of its pen (a tile's `lines`, no `texts` entry), its width factor
from `fit_width_factor` so that it is as wide as laid out. A multiline
text's `\f` naming a shape font draws its run in that font. Setting up
the library (`drafting_font_setup`) changes the tiles' style key, so
open views draw again with the new fonts. Picking and extents still box
a text in the sheets' font. A complex line type's shape is drawn with
`ShapeFont::shape_outline`.

Code: `core/drafting/src/shx/` (`binary.rs` the compiled files,
`source.rs` the sources, `pen.rs` the shape description language,
`text.rs` the texts, `library.rs` the folders and substitution),
`core/model-api/src/drafting_fonts.rs`, `app/drawings/DraftFontReport.cpp`,
`app/drawings/DrawingWorkspaceFonts.cpp`. Tests:
`core/drafting/src/shx/tests.rs` (a text font, a Unicode font, a big
font and an extended big font each compiled, written as a compiled file
and read back, texts measured with each; every pen code; oblique,
backward, upside down, fitted; damaged files refused; the substitution
steps; MitCad Lines' characters),
`core/model-tests/api/src/drafting_fonts_4903_tests.rs` and the UI test
`tools/ui-scripts/drafting-fonts.mitcad-ui` on Linux, Windows and macOS.
