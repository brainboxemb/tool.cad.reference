{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.print — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.print.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.print.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Output", "in_menu": false, "label": "Print", "tab": "Review"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"path: a .pdf file → as drawing.export's for a pdf. The whole drawing as one vector PDF for printing, one page per sheet in the drawing's order, each page its sheet's paper size and asking a viewer to print it at actual size (PrintScaling None): drawing.export with format pdf and no sheets named. Its outside_sheet lists what lies outside any sheet, as drawing.export's does; the PDF is written all the same. The window opens it in the system's PDF viewer (a new tab in a browser) to print from there."
```

**0.73.0**

```json
"path: a .pdf file; lines?: black (default) | kinds; line_colours?: {hidden?, centre?, line?, text?}, read only when lines is kinds; both as drawing.export's → as drawing.export's for a pdf. The drawing as one vector PDF for printing, one page per sheet in the drawing's order, each page its sheet's paper size and asking a viewer to print it at actual size (PrintScaling None): drawing.export with format pdf and the sheets not left out of printing (excluded.print, the sheet panel's Print this sheet). Refused when every sheet is left out. Its outside_sheet lists what lies outside any sheet, as drawing.export's does; the PDF is written all the same. The window opens it in the system's PDF viewer (a new tab in a browser) to print from there."
```

Native metadata comparison only; runtime compatibility is not verified.
