{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "solid.split_face — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-solid.split_face.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/solid.split_face.md)

[Current command](../commands/solid.split_face.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/direction ` | See value pair 2 | See value pair 2 |
| ` /properties/wires ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /description `

**0.50.0**

```json
"Divide faces of a body along a plane, a face of another body (its surface extended), or a\nsketch's curves (along the sketch's normal), without cutting the body: each face becomes\nseveral, and the body keeps its shape."
```

**0.52.0**

```json
"Divide faces of a body along a plane, a face of another body (its surface extended), a\nsketch's curves (along the sketch's normal) or a sketch's 3D curves (along the faces' normal\nat them), without cutting the body: each face becomes several, and the body keeps its shape."
```

#### Value pair 2: ` /properties/direction `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/Point3"
    },
    {
      "type": "null"
    }
  ],
  "description": "With `sketch`: a non-zero direction `[x, y, z]` to sweep the curves along. Default: a\nplanar curve along the sketch's normal, a 3D curve along the mean normal of the faces at\nit. A direction lying along the face all the way along a 3D curve is refused."
}
```

#### Value pair 3: ` /properties/wires `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/StringList"
    },
    {
      "type": "null"
    }
  ],
  "description": "With `sketch`: ids of its 3D curves (drawn lines, arcs and splines, included edges,\nintersection curves) that split instead of its planar curves, each on its own, an open one\nextended past its ends along its end tangents. Default: the planar curves, or every 3D\ncurve of a sketch that has no planar curves."
}
```

Native metadata comparison only; runtime compatibility is not verified.
