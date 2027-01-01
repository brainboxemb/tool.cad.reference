{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.create — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.create.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.create.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"name?: the drawing's name (default: the design's); template?: a built-in's name (drawing.template.list; default iso-a3-part for a part, iso-a2-assembly for an assembly, a design that places components) or a .scdwgt template file (drawing.template.save; a .scdwg drawing file or a .json template file is read too); first_sheet_name?: override the first sheet's name; first_sheet_paper?: override its {size, orientation, dpi}; omit_first_sheet_title_block?: true to start the first sheet without its template title block; standard_views?: true to place the front, top, right and isometric views at a fitted scale on the first sheet; language?: the drawing's content language, a BCP 47 tag (default: the template's, en for the built-ins); units?: \"follow_model\" or one length unit such as \"mm\" (default: the template's); projection?: first or third (angle) (default: the template's, third for the built-ins); font?: the font family its text is set in, by name (default: the template's, the built-in font for the built-ins); text_height?: the height its dimension texts are set at, in millimetres, 1 to 50 (default: the template's, 3.5 for the built-ins); line_group?: the ISO 128 line group its lines are drawn in, by its wide line, one of 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2 (default: the template's, 0.5 for the built-ins); tangent_edges?: hide or show, whether its views draw edges where faces meet smoothly unless a view chooses (default: the template's, hide for the built-ins); source?: another design file to draw instead of this design, which may then be empty: a design file's path of at most 4096 bytes, kept relative to this design's folder when saved. A template with a parts list requires the current design. Adds a drawing of this design (or of the file) made from the template, with ids of its own, and opens it (one undo step of the model). reply?: full (default, as drawing.inspect) or short ({id, name, sheets: [{id, name, views (count)}]})"
```

**0.79.0**

```json
"name?: the drawing's name (default: the design's); template?: a built-in's name (drawing.template.list; default iso-a3-part for a part, iso-a2-assembly for an assembly, a design that places components) or a .scdwgt template file (drawing.template.save; a .scdwg drawing file or a .json template file is read too); first_sheet_name?: override the first sheet's name; first_sheet_paper?: override its {size, orientation, dpi}; omit_first_sheet_title_block?: true to start the first sheet without its template title block; standard_views?: true to place the front, top, right and isometric views at a fitted scale on the first sheet; language?: the drawing's content language, a BCP 47 tag (default: the template's, en for the built-ins); units?: \"follow_model\" or one length unit such as \"mm\" (default: the template's); projection?: first or third (angle) (default: the template's, third for the built-ins); font?: the font family its text is set in, by name (default: the template's, the built-in font for the built-ins); text_height?: the height its dimension texts are set at, in millimetres, 1 to 50 (default: the template's, 3.5 for the built-ins); line_group?: the ISO 128 line group its lines are drawn in, by its wide line, one of 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2 (default: the template's, 0.5 for the built-ins); line_weights?: {layer: width}, a width for any of its layers of lines (visible, hidden, tangent, centre, dimension, section_line, hatching, section_outline: the outline of the material a section cuts, drawn only with a weight of its own, sketch) drawn instead of the line group's: a number of millimetres from 0.05 to 2.11, or text such as \"0.014 in\" (default: the template's); tangent_edges?: hide or show, whether its views draw edges where faces meet smoothly unless a view chooses (default: the template's, hide for the built-ins); source?: another design file to draw instead of this design, which may then be empty: a design file's path of at most 4096 bytes, kept relative to this design's folder when saved. A template with a parts list requires the current design. Adds a drawing of this design (or of the file) made from the template, with ids of its own, and opens it (one undo step of the model). reply?: full (default, as drawing.inspect) or short ({id, name, sheets: [{id, name, views (count)}]})"
```

Native metadata comparison only; runtime compatibility is not verified.
