{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.dimension.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-drawing.dimension.edit.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.edit.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/DimensionSet/properties/linear ` | **Not present** | `` {"description": "A diameter's: shown as a linear dimension running this way (`horizontal`, `vertical` or\n`{\"along\": [x, y]}`), or `null` for a leader again."} `` |
| ` /$defs/DimensionSet/properties/role/description ` | `` "`normal`, `auxiliary` (a reference dimension, in parentheses) or `exact` (a basic dimension,\nboxed); an auxiliary or exact one takes no tolerance." `` | `` "`normal`, `auxiliary` (a reference dimension, in parentheses) or `exact` (a basic dimension,\nboxed); an auxiliary or exact one takes no tolerance. Refused as `tolerance` is." `` |
| ` /$defs/DimensionSet/properties/text_direction ` | **Not present** | `` {"description": "How its text sits: `aligned` with and above its line, or `unidirectional` (horizontal), or\n`null` to sit as the drawing's standard sets it again.", "type": "string"} `` |
| ` /$defs/DimensionSet/properties/tolerance/description ` | `` "Tolerance or ISO 286 fit code (`{plus, minus}`, `{upper, lower}`, or `{fit: \"H7\"}`), or\n`null` to remove it." `` | `` "Tolerance or ISO 286 fit code (`{plus, minus}`, `{upper, lower}`, or `{fit: \"H7\"}`), or\n`null` to remove it. Refused while it shows that of the sketch dimension it was brought in\nfrom: `sketch.dimension_tolerance` changes it there." `` |

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/warnings ` | **Not present** | ` {"description": "What to know about it: a sketch dimension's tolerance it no longer shows, as it measures\nanother way.", "items": {"type": "string"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
