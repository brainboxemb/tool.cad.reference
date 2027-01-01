{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.section.measure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-inspect.section.measure.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.section.measure.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/SecondMoments ` | See value pair 1 | See value pair 1 |
| ` /$defs/SectionBody/properties/centroid ` | **Not present** | ` {"description": "The centre of area of its regions together, in the world (mm); left out without a region.", "items": {"format": "double", "type": "number"}, "maxItems": 3, "minItems": 3, "type": ["array", "null"]} ` |
| ` /$defs/SectionBody/properties/second_moments ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/SecondMoments"}, {"type": "null"}], "description": "The second moments of area of its regions together, about axes through `centroid`."} `` |
| ` /$defs/SectionRegion/properties/second_moments ` | **Not present** | ` {"$ref": "#/$defs/SecondMoments", "description": "Its second moments of area, about axes through its own centroid."} ` |
| ` /$defs/SectionRegion/required ` | ` ["area_mm2", "perimeter_mm", "centroid", "holes"] ` | ` ["area_mm2", "perimeter_mm", "centroid", "holes", "second_moments"] ` |
| ` /properties/x_axis ` | See value pair 6 | See value pair 6 |
| ` /properties/y_axis ` | **Not present** | ` {"description": "The direction of the Y axis: a quarter turn to the left of X, seen from the side the normal\npoints to.", "items": {"format": "double", "type": "number"}, "maxItems": 3, "minItems": 3, "type": "array"} ` |
| ` /required ` | ` ["origin", "normal", "area_mm2", "bodies", "unmeasured"] ` | ` ["origin", "normal", "x_axis", "y_axis", "area_mm2", "bodies", "unmeasured"] ` |

#### Value pair 1: ` /$defs/SecondMoments `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "Second moments of area about a centroid, along the reply's `x_axis` and `y_axis`.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "ixx_mm4": {
      "description": "∫ y² dA (mm⁴): bending about the X axis.",
      "format": "double",
      "type": "number"
    },
    "ixy_mm4": {
      "description": "∫ x·y dA (mm⁴).",
      "format": "double",
      "type": "number"
    },
    "iyy_mm4": {
      "description": "∫ x² dA (mm⁴): bending about the Y axis.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "ixx_mm4",
    "iyy_mm4",
    "ixy_mm4"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /properties/x_axis `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "The direction of the X axis the second moments are about: along the world's X as seen on the\nplane, or its Y on a plane square to X.",
  "items": {
    "format": "double",
    "type": "number"
  },
  "maxItems": 3,
  "minItems": 3,
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
