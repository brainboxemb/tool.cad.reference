{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.extend — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.extend.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sketch.extend.md)

[Current command](../commands/sketch.extend.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/ExtendAt/anyOf ` | ` [{"$ref": "#/$defs/Point2"}, {"items": {"$ref": "#/$defs/Point2"}, "maxItems": 2, "minItems": 2, "type": "array"}] ` | ` [{"$ref": "#/$defs/SketchPickPoint"}, {"items": {"$ref": "#/$defs/SketchPickPoint"}, "maxItems": 2, "minItems": 2, "type": "array"}] ` |
| ` /$defs/ExtendAt/description ` | `` "With `curve`: a point near the end to extend, [x, y] in mm. With `curves`: one point per curve, [[x, y], [x, y]]." `` | `` "With `curve`: a point near the end to extend, [x, y] or [x, y, z] in mm. With `curves`: one point per curve." `` |
| ` /$defs/Point3 ` | See value pair 3 | See value pair 3 |
| ` /$defs/SketchPickPoint ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Point2"}, {"$ref": "#/$defs/Point3"}], "description": "A point in mm: [x, y] on the sketch plane, or [x, y, z] in world space for a 3D sketch curve."} ` |
| ` /anyOf ` | ` [{"required": ["curve", "at"]}, {"required": ["curves"]}] ` | ` [{"properties": {"at": {"$ref": "#/$defs/SketchPickPoint"}}, "required": ["curve", "at"]}, {"properties": {"at": {"items": {"$ref": "#/$defs/SketchPickPoint"}, "maxItems": 2, "minItems": 2, "type": "array"}}, "required": ["curves"]}] ` |

#### Value pair 3: ` /$defs/Point3 `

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
