{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "drawing.template.save — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-drawing.template.save.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/drawing.template.save.md)

[Current command](../commands/drawing.template.save.md)

## Registry fields

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.50.0**

```json
"path: a .scdwg file (a .json name gets the .scdwg file beside it, with the same name) → {path: the file written, bytes, renamed_from?: the .json path asked for}. Writes the drawing open as a template: its sheets, borders, title blocks and the text typed over their cells, its projection, units, language and properties but its number, and nothing it draws or documents (its sources, views, dimensions, balloons, revision rows, and the component each sheet documents). drawing.create and drawing.template.apply take the file as their template; a drawing made from it keeps its own copy, so a later save changes no drawing."
```

**0.52.0**

```json
"path: a .scdwg file (a .json path gets a .scdwg file beside it with the same stem) → {path: the file written, bytes, renamed_from?: the requested .json path}. Saves the open drawing as a template with its sheets, borders, title blocks with their logos and plain-text overrides, sheet notes and sketches with fills, table layouts and symbol definitions, projection, units, language, revision numbering, and drawing properties. It clears the drawing number, sources, views and their notes, dimensions, balloons, placed images, revision rows, table row overrides, and the component each sheet documents. A parts list reads the current design's root when a drawing is created from the template. drawing.create and drawing.template.apply accept the template file. A drawing made from the template gets its own copy."
```

Native metadata comparison only; runtime compatibility is not verified.
