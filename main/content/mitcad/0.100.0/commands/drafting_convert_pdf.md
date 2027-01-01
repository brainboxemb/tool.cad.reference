{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_convert_pdf",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_convert_pdf.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_convert_pdf.json)

2D drafting \> Images and PDF underlays \> \`drafting\_convert\_pdf\`, \`drafting\_pdf\_conversion\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_convert_pdf.json)

## Native command JSON Schema

Converts a PDF underlay of a drawing's 2D drafting to entities in its place (mitcad#8119), one undo step: what it shows of its page as lines, polylines (closed ones stay closed), solid hatches and texts, at its scale and rotation. Other underlays of the page and the PDF file stay. Images are left out; a page with nothing to convert is refused and nothing changes. Result: drawing, handles, lines, polylines, closed, fills, texts, texts\_as\_outlines, left\_out, truncated, notes (what is left out, in words); the query drafting\_pdf\_conversion gives the same beforehand, without handles. Its reference: model\_reference \{"command": "drafting\_convert\_pdf"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_convert_pdf" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` handle ` | ` string ` | Yes | The PDF underlay, by its handle |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): the underlay is in its paper space; left out, in the model space | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_convert_pdf",
    "drawing": "D1",
    "handle": "2A0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Converts a PDF underlay of a drawing's 2D drafting to entities in its place (mitcad#8119), one undo step: what it shows of its page as lines, polylines (closed ones stay closed), solid hatches and texts, at its scale and rotation. Other underlays of the page and the PDF file stay. Images are left out; a page with nothing to convert is refused and nothing changes. Result: drawing, handles, lines, polylines, closed, fills, texts, texts_as_outlines, left_out, truncated, notes (what is left out, in words); the query drafting_pdf_conversion gives the same beforehand, without handles. Its reference: model_reference {\"command\": \"drafting_convert_pdf\"}.",
  "examples": [
    {
      "cmd": "drafting_convert_pdf",
      "drawing": "D1",
      "handle": "2A0"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_convert_pdf"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "handle": {
      "description": "The PDF underlay, by its handle",
      "type": "string"
    },
    "sheet": {
      "description": "A sheet (from 0): the underlay is in its paper space; left out, in the model space",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "handle"
  ],
  "title": "drafting_convert_pdf",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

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
