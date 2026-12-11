{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.unlink_curve_group — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.unlink_curve_group.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.unlink_curve_group.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/SketchSolve/properties/planar_dof/description ` | ` "For a sketch with drawn 3D curves: the planar sketch's own degrees of freedom." ` | ` "For a sketch with drawn 3D curves, or with infinite lines whose points slide along\nthem: the planar sketch's own degrees of freedom, each such point's slide counted (#28843)." ` |
| ` /properties/created ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/created `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
  "properties": {
    "constraints": {
      "description": "Constraint ids, dimensions not among them.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "curves": {
      "description": "Curve ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "dimensions": {
      "description": "Dimension ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "points": {
      "description": "Point ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "wires": {
      "description": "The ids of 3D curves, when the command made any.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "points",
    "curves",
    "constraints",
    "dimensions"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
