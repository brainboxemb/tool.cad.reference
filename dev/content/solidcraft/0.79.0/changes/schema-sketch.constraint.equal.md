{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.constraint.equal — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-sketch.constraint.equal.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.constraint.equal.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/SketchOperand/anyOf ` | See value pair 1 | See value pair 1 |
| ` /description ` | ` "Make two curves equal (two lines the same length, two circles or arcs the same radius, two\nellipses the same size), or each of a list of curves equal to the first, in one undo step." ` | ` "Match lengths for two lines or a 2D line and circular arc, radii for circles and arcs,\nor both half-axes for ellipses. A list matches each curve to the first in one undo step." ` |
| ` /properties/b/description ` | `` "The other line, circle, arc or ellipse, of the same kind as `a` (a circle and an arc go\ntogether). Read when `curves` is not given." `` | `` "A curve of the same kind as `a`, a circle paired with an arc, or a line paired with\na circular arc in a 2D sketch. The line matches the length along the arc in either\npick order. Read when `curves` is not given." `` |
| ` /properties/curves/description ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /$defs/SketchOperand/anyOf `

**0.77.0**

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

**0.79.0**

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
      },
      {
        "required": [
          "plane"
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
      "plane": {
        "description": "An origin plane's name, or a construction plane's name or id: the line where it cuts the sketch.",
        "type": "string"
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

#### Value pair 4: ` /properties/curves/description `

**0.77.0**

```json
"2 to 200 lines, circles or arcs, or ellipses (ids or external edges/curves projected into\nthe sketch first), each made equal to the first. When the key is given (`null` too), `a` and\n`b` are ignored, and so is `if_redundant`."
```

**0.79.0**

```json
"2 to 200 lines, circles or arcs, or ellipses (ids or external edges/curves projected into\nthe sketch first), each made equal to the first. A pair can also be a 2D line and\ncircular arc. When the key is given (`null` too), `a` and\n`b` are ignored, and so is `if_redundant`."
```

Native metadata comparison only; runtime compatibility is not verified.
