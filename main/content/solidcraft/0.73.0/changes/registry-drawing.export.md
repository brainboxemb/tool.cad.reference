{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.export — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.export.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.export.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Output", "in_menu": false, "label": "Export", "tab": "Review"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"sheet: id or name; format?: svg (default) | png | pdf | dxf (millimetres, layers VISIBLE, THIN, HIDDEN, DASHED, TEXT and FILL, each entity at its line's weight; pictures are left out and counted in report.pictures_left_out); pdf only: text?: text (default: real text in an embedded font, selectable and searchable, with the same look) | outlines (glyph outlines only, no text in the file), sheets?: [id or name, ...], one page each in that order (a pdf given neither sheet nor sheets holds every sheet, in the drawing's order), each page the sheet's paper size, its lines and text vector, shaded views and images embedded; path?: a file with the format's extension, required for png and pdf (else the reply holds an svg's or dxf's text, at most 64 MiB); new_file?: true refuses an existing destination (default false); png only: dpi?: 25 to 2400 (default the sheet's own), colour?: grey (default) | black_white | rgb | transparent; paper?: white (default) | blueprint | prussian_blue, whose png is rgb; stamp?: bool (pdf, svg and png; default true for pdf, false for svg and png; refused for dxf): a small provenance line in each sheet's bottom left corner, or above its title block where the line would run into it (`<design> | Rev <revision> | ID <12 hex> | Prov <12 hex> | Signed: <signer's name> (key <last 8 hex of its fingerprint>)`, never the user id's email address; `Unsigned` for a design with no signature), on a PROVENANCE layer, and in a pdf (XMP and Info entries) or svg (<metadata>) the full design hash, provenance head, drawing, revision, signer fingerprint and SolidCraft version, which file.verify_export checks → {sheet, pages? (a pdf's sheets), format, bytes, path | svg | dxf, report: {widths_snapped, pieces_merged, pixels?: [width, height], pictures_left_out?}, stamp?: {design, drawing?, revision?, design_hash, provenance_head?, signer?, signer_fingerprint?, version, line}, stamp_note? (why a stamp asked for is not in the file), views: [{view, status: drawn|placeholder|failed, reason?, stats?}]}. The sheet as drawing.scene draws it: its drawing border, each image on it, then each view's lines, then centre annotations, parts lists and revision tables, then its title block's lines. Refused, naming them, while any view or sketch on the sheet failed or any fill failed or lost its boundary or any image won't decode; a placeholder view draws nothing. Omitted centre annotations are listed in annotation_failures with their reasons. What lies outside a sheet written is listed in outside_sheet: [{kind: outside_sheet, sheet, object: {kind, id}, why}], as drawing.check lists it for those sheets, in page order (a view outside its sheet's drawing space or over its title block; a dimension, centre annotation, balloon, image or table off the paper); the file is written all the same. A view of another configuration evaluates a copy of the design; the design is unchanged."
```

**0.73.0**

```json
"sheet: id or name; format?: svg (default) | png | pdf | dxf (millimetres, layers VISIBLE, THIN, HIDDEN, DASHED, TEXT and FILL, each entity at its line's weight; pictures are left out and counted in report.pictures_left_out); pdf only: text?: text (default: real text in an embedded font, selectable and searchable, with the same look) | outlines (glyph outlines only, no text in the file), sheets?: [id or name, ...], one page each in that order (a pdf given neither sheet nor sheets holds every sheet, in the drawing's order), each page the sheet's paper size, its lines and text vector, shaded views and images embedded; path?: a file with the format's extension, required for png and pdf (else the reply holds an svg's or dxf's text, at most 64 MiB); new_file?: true refuses an existing destination (default false); png only: dpi?: 25 to 2400 (default the sheet's own), colour?: grey (default) | black_white | rgb | transparent; paper?: white (default) | blueprint | prussian_blue, whose png is rgb; lines?: black (default: one ink for every line and word, black on white paper) | kinds (on white paper, each kind in its own colour: a view's hidden lines magenta; a view's chain lines, centre marks and centre lines red; the lines, leaders and arrowheads of dimensions, notes, balloons, feature control frames and datum feature symbols green; their words, and the words of centre annotations and view labels, blue; other lines, fills and words stay black); line_colours?: {hidden?, centre?, line?, text?}, each [r, g, b] as sRGB bytes 0 to 255, your own colour for that kind in place of SolidCraft's, read only when lines is kinds (a kind not given keeps SolidCraft's; another key is refused); lines and line_colours change nothing on a blue paper, in a grey or black_white png or in a dxf; stamp?: bool (pdf, svg and png; default true for pdf, false for svg and png; refused for dxf): a small provenance line in each sheet's bottom left corner, or above its title block where the line would run into it (`<design> | Rev <revision> | ID <12 hex> | Prov <12 hex> | Signed: <signer's name> (key <last 8 hex of its fingerprint>)`, never the user id's email address; `Unsigned` for a design with no signature), on a PROVENANCE layer, and in a pdf (XMP and Info entries) or svg (<metadata>) the full design hash, provenance head, drawing, revision, signer fingerprint and SolidCraft version, which file.verify_export checks → {sheet, pages? (a pdf's sheets), format, bytes, path | svg | dxf, report: {widths_snapped, pieces_merged, pixels?: [width, height], pictures_left_out?}, stamp?: {design, drawing?, revision?, design_hash, provenance_head?, signer?, signer_fingerprint?, version, line}, stamp_note? (why a stamp asked for is not in the file), views: [{view, status: drawn|placeholder|failed, reason?, stats?}]}. The sheet as drawing.scene draws it: its drawing border, each image on it, then each view's lines, then centre annotations, parts lists and revision tables, then its title block's lines. Refused, naming them, while any view or sketch on the sheet failed or any fill failed or lost its boundary or any image won't decode; a placeholder view draws nothing. Omitted centre annotations are listed in annotation_failures with their reasons. What lies outside a sheet written is listed in outside_sheet: [{kind: outside_sheet, sheet, object: {kind, id}, why}], as drawing.check lists it for those sheets, in page order (a view outside its sheet's drawing space or over its title block; a dimension, centre annotation, balloon, image or table off the paper); the file is written all the same. A view of another configuration evaluates a copy of the design; the design is unchanged."
```

Native metadata comparison only; runtime compatibility is not verified.
