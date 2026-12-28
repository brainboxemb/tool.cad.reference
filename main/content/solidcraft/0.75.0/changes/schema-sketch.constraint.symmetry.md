{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "sketch.constraint.symmetry — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-sketch.constraint.symmetry.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.constraint.symmetry.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/ParallelOperand ` | See value pair 1 | See value pair 1 |
| ` /properties/a/description ` | ` "The first point or curve (circles and arcs mirror their centres). It stays; the second\nmoves onto its mirror image." ` | ` "The first point or curve (circles and arcs mirror their centres). It stays; the second\nmoves onto its mirror image. In 3D, either may move unless it is fixed." ` |
| ` /properties/line/$ref ` | ` "#/$defs/SketchOperand" ` | ` "#/$defs/ParallelOperand" ` |
| ` /properties/line/description ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /$defs/ParallelOperand `

**0.74.0**

Not present.

**0.75.0**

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

#### Value pair 4: ` /properties/line/description `

**0.74.0**

```json
"The symmetry line's id, or `x` / `y` for the sketch's own axis (a curve with that id wins;\nan axis becomes a linked construction line, reported in `created`). A point's id (or\n`origin`) instead makes the symmetry about that point. Read when `point` is not given."
```

**0.75.0**

```json
"The symmetry line's id, or `x` / `y` for the sketch's own axis (a curve with that id wins;\nan axis becomes a linked construction line, reported in `created`). A point's id (or\n`origin`) instead makes the symmetry about that point. For 3D points and curves, the plane\nthey mirror across. Read when `point` is not given."
```

Native metadata comparison only; runtime compatibility is not verified.
