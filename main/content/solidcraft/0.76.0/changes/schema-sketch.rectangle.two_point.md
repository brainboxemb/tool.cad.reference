{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.rectangle.two_point — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-sketch.rectangle.two_point.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.rectangle.two_point.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/CornerOrSnap/anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/CornerOrSnap/anyOf `

**0.75.0**

```json
[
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
]
```

**0.76.0**

```json
[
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
    "pattern": "^(mid:|on:|x:|vertex:|sketch:)",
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
]
```

Native metadata comparison only; runtime compatibility is not verified.
