{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "sketch.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-sketch.inspect.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/sketch.inspect.md)

[Current command](../commands/sketch.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /$defs/SketchWire/properties/control ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/WireControlInfo"}, {"type": "null"}], "description": "For a control point spline: its degree and control points; left out otherwise."} ` |
| ` /$defs/WireControlInfo ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/WireControlInfo `

**0.48.1**

Not present.

**0.49.0**

```json
{
  "description": "A control point spline of a 3D sketch: the B-spline over its control points.",
  "properties": {
    "degree": {
      "description": "The degree of the curve (3: cubic). With fewer control points than the degree plus one,\nthe curve has one less than their count.",
      "format": "uint8",
      "maximum": 255,
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "points": {
      "description": "The control points, in order. The curve passes through the first and the last only.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": "array"
    }
  },
  "required": [
    "degree",
    "points"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
