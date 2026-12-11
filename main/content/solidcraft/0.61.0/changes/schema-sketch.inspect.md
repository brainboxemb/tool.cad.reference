{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.inspect.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/created ` | See value pair 1 | See value pair 1 |
| ` /properties/planar_dof/description ` | ` "The planar sketch's own degrees of freedom, its drawn 3D curves' left out (#10608)." ` | ` "The planar sketch's own degrees of freedom, its drawn 3D curves' left out (#10608) and\nits infinite lines' points sliding along them counted (#28843)." ` |

#### Value pair 1: ` /properties/created `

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
