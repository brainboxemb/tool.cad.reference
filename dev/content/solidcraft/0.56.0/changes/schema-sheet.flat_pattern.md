{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sheet.flat_pattern — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sheet.flat_pattern.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sheet.flat_pattern.md)

[Current command](../commands/sheet.flat_pattern.md)

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/BlankAxes ` | See value pair 1 | See value pair 1 |
| ` /$defs/FlatHardware/properties/copy ` | **Not present** | `` {"description": "Which of the feature's holes it is, from 0, as cut: a later cut that removes another of them\ndoesn't change it (`drawing.hardware_callout.add` names a hole by it).", "format": "uint32", "minimum": 0, "type": "integer"} `` |
| ` /$defs/FlatHardware/required ` | ` ["feature", "kind", "thread", "length", "part", "position", "hole_diameter"] ` | ` ["feature", "copy", "kind", "thread", "length", "part", "position", "hole_diameter"] ` |
| ` /properties/blank_angle_deg ` | **Not present** | `` {"description": "The counter-clockwise turn in degrees `[0, 360)`, kept to 0.01°, that brings the blank's\nlength horizontal.", "format": "double", "type": "number"} `` |
| ` /properties/blank_axes ` | **Not present** | `` {"$ref": "#/$defs/BlankAxes", "description": "How the blank's own axes were chosen: `\"bends\"` when aligned to bend lines, or `\"min_area\"`\nwhen taken from the minimum-area enclosing rectangle around the outline."} `` |
| ` /properties/blank_size_mm ` | **Not present** | `` {"description": "The blank's own length and width along its own axes (`[length, width]`, `length >= width`),\nin mm.", "items": {"format": "double", "type": "number"}, "maxItems": 2, "minItems": 2, "type": "array"} `` |
| ` /required ` | ` ["body", "rule", "thickness", "k_factor", "flat_size_mm", "cutout_shapes", "pockets", "bends", "unfolded", "perforations", "bend_zones"] ` | ` ["body", "rule", "thickness", "k_factor", "flat_size_mm", "blank_size_mm", "blank_angle_deg", "blank_axes", "cutout_shapes", "pockets", "bends", "unfolded", "perforations", "bend_zones"] ` |

#### Value pair 1: ` /$defs/BlankAxes `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "How a flat pattern's own blank axes were chosen (`sheet.flat_pattern`).",
  "oneOf": [
    {
      "const": "bends",
      "description": "Aligned to the flat's bend lines.",
      "type": "string"
    },
    {
      "const": "min_area",
      "description": "Minimum-area enclosing rectangle around the flat's outer contours (used when there are no\nbend lines).",
      "type": "string"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
