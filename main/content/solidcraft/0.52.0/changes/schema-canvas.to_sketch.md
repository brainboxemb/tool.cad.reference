{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "canvas.to_sketch — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-canvas.to_sketch.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/canvas.to_sketch.md)

[Current command](../commands/canvas.to_sketch.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/TracePoints ` | See value pair 1 | See value pair 1 |
| ` /properties/at/anyOf ` | ` [{"$ref": "#/$defs/Point2"}, {"type": "null"}] ` | ` [{"$ref": "#/$defs/TracePoints"}, {"type": "null"}] ` |
| ` /properties/at/description ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/TracePoints `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/Point2",
      "description": "One point, [x, y]."
    },
    {
      "description": "Several points.",
      "items": {
        "$ref": "#/$defs/Point2"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    }
  ],
  "description": "`at` of `canvas.to_sketch`: one point, or a list of points (1 to 64) whose regions are traced\ntogether."
}
```

#### Value pair 3: ` /properties/at/description `

**0.50.0**

```json
"A point on the canvas's plane, in mm, [x, y] (as `canvas.calibrate` takes them). Given, only\nthe region of the picture around that point is traced: every pixel joined to it whose colour\nis within `tolerance` of the colour there, instead of the drawing told from the background.\nRefused when the point is off the image or the region is none of it or all of it."
```

**0.52.0**

```json
"A point on the canvas's plane, in mm, [x, y] (as `canvas.calibrate` takes them). Given, only\nthe region of the picture around that point is traced: every pixel joined to it whose colour\nis within `tolerance` of the colour there, instead of the drawing told from the background.\nA list of points traces the regions of all of them together, as one sketch (touching regions\nmake one outline). Refused when a point is off the image or the region is none of it or all of it."
```

Native metadata comparison only; runtime compatibility is not verified.
