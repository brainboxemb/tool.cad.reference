{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.constraint.on_plane — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sketch.constraint.on_plane.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/sketch.constraint.on_plane.md)

[Current command](../commands/sketch.constraint.on_plane.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/PlaneName ` | ` {"description": "xy, yz or xz, in any case and either order.", "pattern": "^([XxYy][XxYy]\|[YyZz][YyZz]\|[XxZz][XxZz])$", "type": "string"} ` | **Not present** |
| ` /$defs/PlaneTarget ` | See value pair 2 | See value pair 2 |
| ` /description ` | ` "Hold 3D points on an origin plane." ` | ` "Hold 3D points on a plane." ` |
| ` /properties/plane/$ref ` | ` "#/$defs/PlaneName" ` | ` "#/$defs/PlaneTarget" ` |
| ` /properties/plane/description ` | ` "The origin plane of the sketch's 3D space." ` | ` "The plane: an origin plane of the sketch's 3D space, a construction plane, or a planar\nmodel face." ` |

#### Value pair 2: ` /$defs/PlaneTarget `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "description": "An origin plane (xy, yz or xz), a construction plane's name, or {face: [x,y,z], body?}: the planar model face through that point.",
  "oneOf": [
    {
      "minLength": 1,
      "type": "string"
    },
    {
      "additionalProperties": false,
      "properties": {
        "body": {
          "type": "string"
        },
        "face": {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "face"
      ],
      "type": "object"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
