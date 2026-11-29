{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "drawing.sheet.delete — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/registry-drawing.sheet.delete.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/drawing.sheet.delete.md)

[Current command](../commands/drawing.sheet.delete.md)

## Registry fields

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.49.0**

```json
"sheet: id or name (a drawing keeps at least one); contents?: delete, to delete the views on it, their dimensions and balloons, and the images and sheet sketches and fills on it, with it (without it a sheet with anything on it is refused, naming what) → the drawing's sheets. One undo step."
```

**0.50.0**

```json
"sheet: id or name (a drawing keeps at least one); contents?: delete, to delete the views on it, their dimensions, notes, centre marks, centre lines and balloons, and the images and sheet sketches and fills on it, with it (without it a sheet with anything on it is refused, naming what) → the drawing's sheets. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
