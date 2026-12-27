{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "inspect.curvature_comb — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-inspect.curvature_comb.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.curvature_comb.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /properties/curves/description ` | ` "Sketch curve ids (the first 1000 are used)." ` | ` "Sketch curve ids, flat or 3D (the first 1000 are used)." ` |

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/CurvatureCombs/properties/joins ` | **Not present** | ` {"description": "Where two of the curves and edges meet end to end. Omitted when none do.", "items": {"$ref": "#/$defs/CurveJoin"}, "type": "array"} ` |
| ` /$defs/CurveJoin ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/CurveJoin `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "description": "Where an end of one curve or edge meets an end of another, within 0.001 mm. A reply lists the\nfirst 1000.",
  "properties": {
    "angle_deg": {
      "description": "How far the second turns from the first running on (degrees, 0 to 180); 0 is tangent.",
      "format": "double",
      "type": "number"
    },
    "at": {
      "description": "The first one's end.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "curvature_jump_per_mm": {
      "description": "The length of the difference between their curvature vectors there (1/mm); 0 at a tangent\njoin is curvature-continuous (G2).",
      "format": "double",
      "type": "number"
    },
    "curves": {
      "description": "The two, named as in the reply's list.",
      "items": {
        "type": "string"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "curves",
    "at",
    "angle_deg",
    "curvature_jump_per_mm"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
