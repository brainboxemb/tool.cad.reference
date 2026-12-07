{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "drawing.template.save — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-drawing.template.save.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/drawing.template.save.md)

[Current command](../commands/drawing.template.save.md)

## Registry fields

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` state ` | **Not present** | ` {"checked": null, "pressed": false} ` |

#### Value pair 1: ` params `

**0.56.0**

```json
"path: a .scdwg file (a .json path gets a .scdwg file beside it with the same stem) → {path: the file written, bytes, renamed_from?: the requested .json path}. Saves the open drawing as a template with its sheets, borders, title blocks with their logos and plain-text overrides, sheet notes and sketches with fills, table layouts and symbol definitions, projection, units, language, revision numbering, and drawing properties. It clears the drawing number, sources, views with everything in them (notes, dimensions, balloons, placed symbols, GD&T frames and datum features), placed images, revision rows, table row overrides, and the component each sheet documents. A parts list reads the current design's root when a drawing is created from the template. drawing.create and drawing.template.apply accept the template file. A drawing made from the template gets its own copy."
```

**0.57.0**

```json
"path: a .scdwgt file (a .json or .scdwg path gets a .scdwgt file beside it with the same stem) → {path: the file written, bytes, renamed_from?: the requested .json or .scdwg path}. Saves the open drawing as a template with its sheets, borders, title blocks with their logos and plain-text overrides, sheet notes and sketches with fills, table layouts and symbol definitions, projection, units, language, tangent edges, revision numbering, and drawing properties. It clears the drawing number, sources, views with everything in them (notes, dimensions, balloons, placed symbols, GD&T frames and datum features), placed images, revision rows, table row overrides, and the component each sheet documents. A parts list reads the current design's root when a drawing is created from the template. drawing.create and drawing.template.apply accept the template file. A drawing made from the template gets its own copy."
```

Native metadata comparison only; runtime compatibility is not verified.
