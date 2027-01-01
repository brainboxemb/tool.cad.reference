{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_pdf_conversion",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_pdf_conversion.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_pdf_conversion.json)

2D drafting \> Images and PDF underlays \> \`drafting\_convert\_pdf\`, \`drafting\_pdf\_conversion\`

## Native reference text

#### `drafting_convert_pdf`, `drafting_pdf_conversion`

```json
{"cmd": "drafting_convert_pdf", "drawing": "D1", "handle": "2B"}
{"query": "drafting_pdf_conversion", "drawing": "D1", "handle": "2B"}
```

- Replaces one PDF underlay with what it shows of its page, one undo step
  (`Convert a PDF`); `sheet` as above. The entities take its place in the
  draw order, on its layer, at its position, scale and rotation, in the
  drawing's unit. Other underlays of the page stay, and the PDF file is not
  touched; the page's definition goes with its last underlay.
- Strokes become `LINE`s and `LWPOLYLINE`s (a closed one stays closed) with
  the page's color and the nearest standard line weight, fills solid
  `HATCH`es with their holes, texts `TEXT`s at their place, height and width
  in a text style of their font's family. The letters a text was drawn with
  are then left out.
- Only what is visible: the layers the underlay shows, inside the page, its
  clipping paths and the underlay's clip boundary, cut there. A white
  background of the whole page is left out. The underlay's fade and contrast
  are not kept; a monochrome one's entities have its own color.
- Limits: curves are the polylines the reader makes of them (0.05 mm on the
  page), each dash of a dashed line is a line, bold and italic are not kept,
  and at most 200,000 entities are made. Images, shadings and patterns
  MitCad does not draw, and texts in a font that is not embedded and not
  read or that a clip cuts, are left out. A text whose letters the file does
  not name, or drawn with outlines that a clip cuts, stays as outlines, and
  so does an outlined text of a page attached before this conversion was
  there: attach the page again.
- Result: `drawing`, `handles`, `lines`, `polylines`, `closed` (of the
  polylines), `fills`, `texts`, `texts_as_outlines`, `left_out` (`images`,
  `texts`, `shadings`), `truncated` and `notes` (what is left out, in
  sentences). The query gives the same without `handles` and changes
  nothing.
- Refused, with nothing changed: another entity, one on a locked layer, a
  page that was not read, and a page with nothing to convert (`The PDF page
  is an image, with no lines or texts to convert. The PDF is unchanged.`).

Code: `core/drafting/src/underlay/convert.rs`; tests:
`core/model-tests/api/src/drafting_convert_pdf_8119_tests.rs`.
