{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.sketch.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-drawing.sketch.create.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.sketch.create.md)

[Current command](../commands/drawing.sketch.create.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/owner/description ` | ` "Exact sheet id in the open drawing, as returned by drawing.inspect." ` | ` "Exact sheet or view id in the open drawing, as returned by drawing.inspect." ` |
| ` /properties/view ` | **Not present** | ` {"default": null, "description": "Host Sheet tile displaying the owner's sheet; omitted in a headless session.", "format": "uint64", "maximum": 9007199254740992, "minimum": 1, "type": ["integer", "null"]} ` |

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/Point/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/sketching_view ` | **Not present** | ` {"description": "Stable host Sheet tile; distinct from the drawing view owning the geometry.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /properties/view ` | **Not present** | ` {"description": "The view it belongs to; left out for a sheet's own sketch.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
