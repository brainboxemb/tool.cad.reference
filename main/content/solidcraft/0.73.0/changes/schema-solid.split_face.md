{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.split_face — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-solid.split_face.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.split_face.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FaceRefs/description ` | ` "The faces, 1 to 1000." ` | ` "The faces, 1 to 4096." ` |
| ` /$defs/FaceRefs/maxItems ` | ` 1000 ` | ` 4096 ` |
| ` /$defs/ToolFace/description ` | See value pair 3 | See value pair 3 |
| ` /properties/direction/description ` | See value pair 4 | See value pair 4 |
| ` /properties/face_bodies ` | **Not present** | `` {"default": null, "description": "One body name per face pick, for a split across several bodies. Omit `body` when using this.", "items": {"type": "string"}, "maxItems": 1000, "minItems": 1, "type": ["array", "null"]} `` |
| ` /properties/tool/description ` | ` "A face of a body to split along, its surface extended." ` | ` "A face of a body to split along, its surface extended (a plane, a cylinder or a cone runs\non by itself; a bounded surface, such as a spline's, is continued straight past the edges\nwhere its cut would end inside the faces)." ` |

#### Value pair 3: ` /$defs/ToolFace/description `

**0.61.0**

```json
"A face of a body, its surface extended: the body's name and a point in mm on the face."
```

**0.73.0**

```json
"A face of a body, its surface extended (a plane, a cylinder or a cone runs on by itself; a bounded surface, such as a spline's, is continued straight past the edges where its cut would end inside what it cuts): the body's name and a point in mm on the face."
```

#### Value pair 4: ` /properties/direction/description `

**0.61.0**

```json
"With `sketch`: a non-zero direction `[x, y, z]` to sweep the curves along. Default: a\nplanar curve along the sketch's normal, a 3D curve along the mean normal of the faces at\nit. A direction lying along the face all the way along a 3D curve is refused."
```

**0.73.0**

```json
"With `sketch`: a non-zero direction `[x, y, z]` to sweep the curves along. Default: a\nplanar curve along the sketch's normal, a 3D curve along the mean normal of the faces at\nit, a closed one that lies on the faces cutting them along itself only. A direction given\nsweeps it through all of `faces`: a loop on the front of a cylinder cuts the back too. A\ndirection lying along the face all the way along a 3D curve is refused."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FeatureNotice/properties/contact/description ` | `` "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold)." `` | `` "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold)." `` |
| ` /$defs/PickedEdge ` | See value pair 2 | See value pair 2 |
| ` /properties/error ` | **Not present** | `` {"description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.", "type": ["string", "null"]} `` |
| ` /properties/ms/description ` | ` "How long the feature took to evaluate, in milliseconds." ` | `` "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since)." `` |
| ` /properties/picks ` | See value pair 5 | See value pair 5 |

#### Value pair 2: ` /$defs/PickedEdge `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Where one edge pick of a fillet or chamfer landed.",
  "properties": {
    "body": {
      "description": "The body the edge is on.",
      "type": "string"
    },
    "distance": {
      "description": "The distance from the pick to the edge, in mm; `null` where none is measured (a seam).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "edge": {
      "description": "The edge's name (as `model.faces` names its faces); empty when it has none.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "index": {
      "description": "The edge's index in its body's edge order (as `body_topology` lists them).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pick": {
      "description": "The point picked.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "pick",
    "body",
    "edge",
    "index",
    "distance"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /properties/picks `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A new fillet's or chamfer's edge picks, in the order given: the edge each one took and\nhow far the pick was from it. A pick farther off than a five-hundredth of its body's size\n(at least 0.001 mm) is also named in `warning`. Left out by every other feature.",
  "items": {
    "$ref": "#/$defs/PickedEdge"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
