{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "inspect.measure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-inspect.measure.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/inspect.measure.md)

[Current command](../commands/inspect.measure.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/mode ` | **Not present** | ` {"$ref": "#/$defs/MeasureRegionMode", "description": "Intersects (default) includes touching boxes; inside requires full containment."} ` |
| ` /properties/within ` | **Not present** | ` {"$ref": "#/$defs/MeasureRegion", "description": "Limit the bodies to a world-coordinate box (mm), inclusive of its boundary."} ` |

#### Value pair 1: ` /$defs `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "MeasureRegion": {
    "additionalProperties": false,
    "description": "The world-coordinate box used to filter measured bodies.",
    "properties": {
      "max": {
        "$ref": "#/$defs/Point3"
      },
      "min": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "min",
      "max"
    ],
    "type": "object"
  },
  "MeasureRegionMode": {
    "description": "How a body's bounding box must meet the query region.",
    "enum": [
      "intersects",
      "inside"
    ],
    "type": "string"
  },
  "Point3": {
    "anyOf": [
      {
        "items": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      {
        "properties": {
          "x": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "y": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "z": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          }
        },
        "required": [
          "x",
          "y",
          "z"
        ],
        "type": "object"
      }
    ],
    "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
