{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.blend_curve — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.blend_curve.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.blend_curve.md)

[Current command](../commands/sketch.blend_curve.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/SketchPoint/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/SketchPoint/description ` | ` "A sketch point: [x, y] in mm (a coordinate may be an expression over the design's parameters), an existing point's id such as \"l1.end\", or {ref} or {at}." ` | ` "A sketch point: [x, y] in mm (a coordinate may be an expression over the design's parameters or over another point's coordinate, \"p1.x\"), an existing point's id such as \"l1.end\", or {ref} or {at}." ` |

#### Value pair 1: ` /$defs/SketchPoint/anyOf `

**0.43.0**

```json
[
  {
    "$ref": "#/$defs/Point2"
  },
  {
    "description": "[x, y] where a coordinate may be an expression over the design's parameters, such as [\"w / 2\", 5]: a point that follows the parameters and is fixed; text naming no parameter, such as \"5\", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the point.",
    "items": {
      "$ref": "#/$defs/LengthExpr"
    },
    "maxItems": 2,
    "minItems": 2,
    "type": "array"
  },
  {
    "description": "An existing point's id such as \"l1.end\" or \"p3\", or a snap such as \"mid:l1\".",
    "type": "string"
  },
  {
    "description": "An existing point by id.",
    "properties": {
      "ref": {
        "type": "string"
      }
    },
    "required": [
      "ref"
    ],
    "type": "object"
  },
  {
    "description": "A point by place.",
    "properties": {
      "at": {
        "$ref": "#/$defs/Point2"
      }
    },
    "required": [
      "at"
    ],
    "type": "object"
  }
]
```

**0.45.0**

```json
[
  {
    "$ref": "#/$defs/Point2"
  },
  {
    "description": "[x, y] where a coordinate may be an expression over the design's parameters and the sketch's other points (\"p1.x\"), such as [\"w / 2\", 5]: a point that follows the parameters and is fixed; text naming no parameter, such as \"5\", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the point.",
    "items": {
      "$ref": "#/$defs/LengthExpr"
    },
    "maxItems": 2,
    "minItems": 2,
    "type": "array"
  },
  {
    "description": "An existing point's id such as \"l1.end\" or \"p3\", or a snap such as \"mid:l1\".",
    "type": "string"
  },
  {
    "description": "An existing point by id.",
    "properties": {
      "ref": {
        "type": "string"
      }
    },
    "required": [
      "ref"
    ],
    "type": "object"
  },
  {
    "description": "A point by place.",
    "properties": {
      "at": {
        "$ref": "#/$defs/Point2"
      }
    },
    "required": [
      "at"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
