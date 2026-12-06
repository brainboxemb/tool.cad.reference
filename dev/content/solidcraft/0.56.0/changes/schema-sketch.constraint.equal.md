{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.constraint.equal — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.constraint.equal.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sketch.constraint.equal.md)

[Current command](../commands/sketch.constraint.equal.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/EqualCurves ` | **Not present** | ` {"anyOf": [{"type": "string"}, {"items": {"$ref": "#/$defs/SketchOperand"}, "maxItems": 10000, "type": "array"}], "description": "A list of curve ids or external edges/curves (projected into the sketch first)."} ` |
| ` /$defs/SketchNames ` | ` {"anyOf": [{"type": "string"}, {"items": {"type": "string"}, "maxItems": 10000, "type": "array"}], "description": "An id, or a list of ids."} ` | **Not present** |
| ` /$defs/SketchOperand/anyOf ` | See value pair 3 | See value pair 3 |
| ` /properties/curves/anyOf ` | ` [{"$ref": "#/$defs/SketchNames"}, {"type": "null"}] ` | ` [{"$ref": "#/$defs/EqualCurves"}, {"type": "null"}] ` |
| ` /properties/curves/description ` | `` "2 to 200 lines, circles or arcs, or ellipses (ids), each made equal to the first. When the key is given\n(`null` too), `a` and `b` are ignored, and so is `if_redundant`." `` | `` "2 to 200 lines, circles or arcs, or ellipses (ids or external edges/curves projected into\nthe sketch first), each made equal to the first. When the key is given (`null` too), `a` and\n`b` are ignored, and so is `if_redundant`." `` |

#### Value pair 3: ` /$defs/SketchOperand/anyOf `

**0.54.1**

```json
[
  {
    "type": "string"
  },
  {
    "anyOf": [
      {
        "required": [
          "edge"
        ]
      },
      {
        "required": [
          "vertex"
        ]
      }
    ],
    "properties": {
      "body": {
        "type": "string"
      },
      "edge": {
        "$ref": "#/$defs/Point3"
      },
      "vertex": {
        "$ref": "#/$defs/Point3"
      }
    },
    "type": "object"
  }
]
```

**0.56.0**

```json
[
  {
    "type": "string"
  },
  {
    "anyOf": [
      {
        "required": [
          "edge"
        ]
      },
      {
        "required": [
          "vertex"
        ]
      },
      {
        "required": [
          "sketch",
          "curve"
        ]
      },
      {
        "required": [
          "sketch",
          "point"
        ]
      },
      {
        "required": [
          "axis"
        ]
      }
    ],
    "properties": {
      "axis": {
        "enum": [
          "X",
          "Y",
          "Z"
        ],
        "type": "string"
      },
      "body": {
        "type": "string"
      },
      "curve": {
        "type": "string"
      },
      "edge": {
        "$ref": "#/$defs/Point3"
      },
      "point": {
        "type": "string"
      },
      "sketch": {
        "$ref": "#/$defs/SketchKey"
      },
      "vertex": {
        "$ref": "#/$defs/Point3"
      }
    },
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
