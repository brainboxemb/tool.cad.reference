{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.rectangle.two_point — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.rectangle.two_point.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.rectangle.two_point.md)

[Current command](../commands/sketch.rectangle.two_point.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/CornerOrSnap ` | See value pair 1 | See value pair 1 |
| ` /$defs/CornerPoint ` | See value pair 2 | See value pair 2 |
| ` /$defs/Point3 ` | See value pair 3 | See value pair 3 |
| ` /properties/p0/$ref ` | ` "#/$defs/CornerPoint" ` | ` "#/$defs/CornerOrSnap" ` |
| ` /properties/p0/description ` | ` "One corner. A coordinate typed as an expression holds the corner where the parameters put it." ` | ` "One corner. A coordinate typed as an expression holds the corner where the parameters put\nit; a snap holds it on the curve, midpoint, crossing or model vertex it names." ` |
| ` /properties/p1/$ref ` | ` "#/$defs/CornerPoint" ` | ` "#/$defs/CornerOrSnap" ` |
| ` /properties/p1/description ` | `` "The opposite corner. It must differ from `p0` in both x and y." `` | `` "The opposite corner, given as `p0` is. It must differ from `p0` in both x and y." `` |

#### Value pair 1: ` /$defs/CornerOrSnap `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/Point2"
    },
    {
      "items": {
        "$ref": "#/$defs/LengthExpr"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    {
      "pattern": "^(mid:|on:|x:|vertex:)",
      "type": "string"
    },
    {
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
  ],
  "description": "A corner: [x, y] or {x, y} in mm, or [x, y] where a coordinate is an expression over the design's parameters and the sketch's other points (\"p1.x\"), such as [\"w / 2\", 5]: the corner is then fixed and follows the parameters; text naming no parameter, such as \"5\", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the corner. Or a snap that holds the corner there: \"mid:<line>\" (the line's midpoint), \"on:<curve>:x,y\" (on the curve, near x,y), \"x:<a>+<b>:x,y\" (at the crossing of two curves, near x,y), \"vertex:x,y,z\" or {vertex: [x,y,z]} (a model vertex, projected) or {on_edge: [x,y,z]} (a point on a model edge, projected). Not a point's id."
}
```

#### Value pair 2: ` /$defs/CornerPoint `

**0.45.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/Point2"
    },
    {
      "items": {
        "$ref": "#/$defs/LengthExpr"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  ],
  "description": "A corner: [x, y] or {x, y} in mm, or [x, y] where a coordinate is an expression over the design's parameters and the sketch's other points (\"p1.x\"), such as [\"w / 2\", 5]: the corner is then fixed and follows the parameters; text naming no parameter, such as \"5\", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the corner. Not a point's id or a snap."
}
```

**0.48.1**

Not present.

#### Value pair 3: ` /$defs/Point3 `

**0.45.0**

Not present.

**0.48.1**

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

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/Created/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/RectCorners/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/RectSides/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
