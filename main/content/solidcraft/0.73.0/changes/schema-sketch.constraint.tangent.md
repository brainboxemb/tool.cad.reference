{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.constraint.tangent — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.constraint.tangent.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.constraint.tangent.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ParallelOperand ` | See value pair 1 | See value pair 1 |
| ` /$defs/SketchOperand ` | See value pair 2 | See value pair 2 |
| ` /description ` | ` "Make two curves, a curve and a sketch axis, or a curve's end point and another curve,\ntangent. Two different curves are needed." ` | ` "Make two curves, a curve and a sketch axis, or a curve's end point and another curve,\ntangent. Two different curves are needed. In a 3D sketch, also a drawn 3D curve and a\n2D curve, a model edge, or a plane." ` |
| ` /properties/a/$ref ` | ` "#/$defs/SketchOperand" ` | ` "#/$defs/ParallelOperand" ` |
| ` /properties/a/description ` | See value pair 5 | See value pair 5 |
| ` /properties/b/$ref ` | ` "#/$defs/SketchOperand" ` | ` "#/$defs/ParallelOperand" ` |
| ` /properties/b/description ` | `` "The other curve or end point, as `a`." `` | `` "The other curve, end point or plane, as `a`." `` |

#### Value pair 1: ` /$defs/ParallelOperand `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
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
    },
    {
      "properties": {
        "body": {
          "type": "string"
        },
        "face": {
          "$ref": "#/$defs/Point3"
        }
      },
      "required": [
        "face"
      ],
      "type": "object"
    }
  ],
  "description": "A sketch line by its id, or a model edge {\"edge\": [x, y, z], \"body\"?} or vertex {\"vertex\": [x, y, z], \"body\"?}, projected into the sketch first. In a 3D sketch also a plane: xy, yz or xz, a construction plane's name, or a planar model face {\"face\": [x, y, z], \"body\"?}."
}
```

#### Value pair 2: ` /$defs/SketchOperand `

**0.61.0**

```json
{
  "anyOf": [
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
  ],
  "description": "A sketch point or curve by its id, or a model edge {\"edge\": [x, y, z], \"body\"?} or vertex {\"vertex\": [x, y, z], \"body\"?}, projected into the sketch first."
}
```

**0.73.0**

Not present.

#### Value pair 5: ` /properties/a/description `

**0.61.0**

```json
"A curve's id, or `x` / `y` for the sketch's own axis (a curve with that id wins; an axis becomes a linked construction line, reported in `created`), or a model edge, or the end point of a line or an arc (such as `l1.end`): that end then lies on the other curve, and its curve is tangent there (`constraints` lists both)."
```

**0.73.0**

```json
"A curve's id, or `x` / `y` for the sketch's own axis (a curve with that id wins; an axis becomes a linked construction line, reported in `created`), or a model edge, or the end point of a line or an arc (such as `l1.end`): that end then lies on the other curve, and its curve is tangent there (`constraints` lists both). In a 3D sketch also a plane: `xy`, `yz` or `xz`, a construction plane's name, or a planar model face `{face: [x, y, z], body?}`."
```

Native metadata comparison only; runtime compatibility is not verified.
