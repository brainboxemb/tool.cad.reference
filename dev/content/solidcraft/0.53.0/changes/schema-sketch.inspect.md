{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-sketch.inspect.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/sketch.inspect.md)

[Current command](../commands/sketch.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/SketchWire/properties/ink_color ` | **Not present** | ` {"description": "Custom brush stroke sRGB color, when set.", "items": {"format": "uint8", "maximum": 255, "minimum": 0, "type": "integer"}, "maxItems": 3, "minItems": 3, "type": ["array", "null"]} ` |
| ` /$defs/SketchWire/properties/ink_diameter ` | **Not present** | ` {"description": "Brush stroke diameter in millimetres, when set.", "format": "double", "type": ["number", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
