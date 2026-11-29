{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.print — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-drawing.print.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.print.md)

[Current command](../commands/drawing.print.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` disabled_reason ` | ` "not supported yet (issue #4890)" ` | ` "open a drawing first (drawing.open, or drawing.create)" ` |
| ` icon ` | ` "drawing_print" ` | ` "export" ` |
| ` params ` | See value pair 3 | See value pair 3 |
| ` planned ` | ` "4890" ` | **Not present** |
| ` shortcut ` | ` null ` | ` "Ctrl+P" ` |

#### Value pair 3: ` params `

**0.45.0**

```json
""
```

**0.48.1**

```json
"path: a .pdf file → as drawing.export's for a pdf. The whole drawing as one vector PDF for printing, one page per sheet in the drawing's order, each page its sheet's paper size and asking a viewer to print it at actual size (PrintScaling None): drawing.export with format pdf and no sheets named. The window opens it in the system's PDF viewer (a new tab in a browser) to print from there."
```

Native metadata comparison only; runtime compatibility is not verified.
