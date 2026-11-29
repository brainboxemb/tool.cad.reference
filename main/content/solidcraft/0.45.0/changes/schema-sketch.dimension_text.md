{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.dimension_text — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.dimension_text.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.dimension_text.md)

[Current command](../commands/sketch.dimension_text.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/SketchSolve/properties/dof/description ` | ` "The degrees of freedom left." ` | ` "The degrees of freedom left, a sketch's drawn 3D curves' included (#10608)." ` |
| ` /$defs/SketchSolve/properties/planar_dof ` | **Not present** | ` {"description": "For a sketch with drawn 3D curves: the planar sketch's own degrees of freedom.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /$defs/SketchSolve/properties/wires_solved ` | **Not present** | ` {"description": "For a sketch with drawn 3D curves: whether its 3D constraints hold.", "type": ["boolean", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
