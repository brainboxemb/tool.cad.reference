{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.trim — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.trim.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sketch.trim.md)

[Current command](../commands/sketch.trim.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/Point3 ` | See value pair 1 | See value pair 1 |
| ` /$defs/SketchPickPoint ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Point2"}, {"$ref": "#/$defs/Point3"}], "description": "A point in mm: [x, y] on the sketch plane, or [x, y, z] in world space for a 3D sketch curve."} ` |
| ` /properties/at/$ref ` | ` "#/$defs/Point2" ` | ` "#/$defs/SketchPickPoint" ` |
| ` /properties/at/description ` | ` "A point on the piece to remove, in mm." ` | `` "A point on the piece to remove, in mm (`[x, y]` on the sketch plane, or `[x, y, z]` in\nworld space for a 3D sketch curve)." `` |

#### Value pair 1: ` /$defs/Point3 `

**0.54.1**

Not present.

**0.56.0**

```json
{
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
```

Native metadata comparison only; runtime compatibility is not verified.
