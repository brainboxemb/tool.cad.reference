{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.spline.control_point_5 — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.spline.control_point_5.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.spline.control_point_5.md)

[Current command](../commands/sketch.spline.control_point_5.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/Periodic ` | See value pair 1 | See value pair 1 |
| ` /$defs/PeriodicNever ` | ` {"const": false, "description": "Not available for a control point spline: only false is accepted. Default: false.", "type": "boolean"} ` | **Not present** |
| ` /$defs/SnapPoint/anyOf ` | See value pair 3 | See value pair 3 |
| ` /properties/periodic/$ref ` | ` "#/$defs/PeriodicNever" ` | ` "#/$defs/Periodic" ` |
| ` /properties/periodic/description ` | ` "Refused as true: only a cubic fit point spline can be periodic. Default: false." ` | ` "Close the control polygon into a loop. Default: false." ` |

#### Value pair 1: ` /$defs/Periodic `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "Close the spline. A fit spline passes smoothly through its points (cubic, at least 3 distinct points); a control point spline wraps its control polygon into a loop (degree 3 or 5, at least degree + 1 points). Default: false.",
  "type": "boolean"
}
```

#### Value pair 3: ` /$defs/SnapPoint/anyOf `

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
  },
  {
    "description": "A model vertex [x, y, z] in mm, projected into the sketch.",
    "properties": {
      "vertex": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "vertex"
    ],
    "type": "object"
  },
  {
    "description": "A point on a model edge [x, y, z] in mm, projected into the sketch.",
    "properties": {
      "on_edge": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "on_edge"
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
  },
  {
    "description": "A model vertex [x, y, z] in mm, projected into the sketch.",
    "properties": {
      "vertex": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "vertex"
    ],
    "type": "object"
  },
  {
    "description": "A point on a model edge [x, y, z] in mm, projected into the sketch.",
    "properties": {
      "on_edge": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "on_edge"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
