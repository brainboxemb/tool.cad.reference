{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "drawing.dimension.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-drawing.dimension.edit.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/drawing.dimension.edit.md)

[Current command](../commands/drawing.dimension.edit.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /$defs/DimensionSet/description ` | `` "What `drawing.dimension.edit` changes, each only when given. What a dimension measures isn't\none of them: to measure something else, add a new one." `` | `` "What `drawing.dimension.edit` changes, each only when given. What a dimension measures isn't\none of them, a set's targets aside: to measure something else, add a new one." `` |
| ` /$defs/DimensionSet/properties/direction/description ` | ` "A linear, length or chain dimension's." ` | ` "A linear, length, chain or set dimension's." ` |
| ` /$defs/DimensionSet/properties/targets ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/TargetsSet"}, {"type": "null"}], "description": "A set's targets: some taken out by number, then some added after the rest. It stays the\none dimension."} ` |
| ` /$defs/DrawingDimensionCorner ` | See value pair 4 | See value pair 4 |
| ` /$defs/TargetsSet ` | See value pair 5 | See value pair 5 |

#### Value pair 4: ` /$defs/DrawingDimensionCorner `

**0.48.1**

Not present.

**0.49.0**

```json
{
  "anyOf": [
    {
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "type": "object"
    }
  ],
  "description": "A corner: a point [x, y, z] in the design's frame, or {point} or {edges: [2 to 16 edges that meet there]}, or {centre: an edge that is a circle or an arc} for its centre (a hole's), with path? as an edge's."
}
```

#### Value pair 5: ` /$defs/TargetsSet `

**0.48.1**

Not present.

**0.49.0**

```json
{
  "additionalProperties": false,
  "description": "The targets a set's edit takes out and adds.",
  "properties": {
    "add": {
      "description": "Corners added after the targets that stay.",
      "items": {
        "$ref": "#/$defs/DrawingDimensionCorner"
      },
      "type": "array"
    },
    "remove": {
      "default": [],
      "description": "Targets taken out, by their numbers from 0 in the set as it is; each once.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
