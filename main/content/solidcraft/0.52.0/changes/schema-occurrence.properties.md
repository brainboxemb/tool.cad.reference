{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "occurrence.properties — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-occurrence.properties.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/occurrence.properties.md)

[Current command](../commands/occurrence.properties.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/OccurrencePlacement ` | See value pair 1 | See value pair 1 |
| ` /$defs/PlacementPose ` | See value pair 2 | See value pair 2 |
| ` /properties/placement ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/OccurrencePlacement"}, {"type": "null"}], "description": "Where it sits, in its parent and in the world, pending moves included."} ` |

#### Value pair 1: ` /$defs/OccurrencePlacement `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "Where an occurrence sits: in its parent component and in the world.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "in_parent": {
      "$ref": "#/$defs/PlacementPose",
      "description": "Its own placement, in the component it is placed in."
    },
    "world": {
      "$ref": "#/$defs/PlacementPose",
      "description": "Its placement in the world: every placement above it applied."
    }
  },
  "required": [
    "in_parent",
    "world"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/PlacementPose `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "Where an occurrence sits in one frame, in the forms `occurrence.move` takes.",
  "properties": {
    "angle_deg": {
      "description": "The turn about `axis`, in degrees, from 0 to 180.",
      "format": "double",
      "type": "number"
    },
    "axis": {
      "description": "The unit axis of its turn from the frame's axes. No turn: +Z.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "matrix": {
      "description": "The same placement as three rows of four: the rotation, with the translation in the last\ncolumn of each row.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": "array"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "position": {
      "description": "Its origin, in mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "position",
    "axis",
    "angle_deg",
    "matrix"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
