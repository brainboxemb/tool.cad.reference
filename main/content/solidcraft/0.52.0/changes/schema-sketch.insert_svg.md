{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sketch.insert_svg — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-sketch.insert_svg.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/sketch.insert_svg.md)

[Current command](../commands/sketch.insert_svg.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/dpi ` | See value pair 1 | See value pair 1 |
| ` /properties/simplify ` | See value pair 2 | See value pair 2 |
| ` /properties/text/description ` | `` "The drawing itself, as text. Wins over `path`. At most 16 MiB (`MAX_DRAWING_BYTES`)." `` | `` "The drawing itself, as text. Wins over `path`. At most 64 MiB (`MAX_DRAWING_BYTES`)." `` |

#### Value pair 1: ` /properties/dpi `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "default": null,
  "description": "The dots per inch an SVG's pixels (its user units, and lengths without a unit) are read at,\n1 to 10000: a file drawn at 72 dpi comes in at the size it was drawn at with 72. Lengths\nwith their own unit (`mm`, `in`, `pt`) keep it. Default: 96, as CSS has it. For SVG\ndrawings; a DXF has no pixels.",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
}
```

#### Value pair 2: ` /properties/simplify `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "default": null,
  "description": "How far in mm a removed vertex may lie from the outline kept, measured on the drawing as\nit is drawn (the same at any `scale`), 0 to 100 (a value outside is brought inside, and\nnever more than a hundredth of the drawing). Runs of consecutive lines that meet end to\nend are replaced by fewer lines that follow them within it, so a dense drawing comes in\nwith fewer curves; arcs, circles, ellipses, splines, conics and text stay as drawn.\nDefault: 0, every edge as drawn.",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
