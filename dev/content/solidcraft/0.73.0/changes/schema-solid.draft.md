{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.draft — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-solid.draft.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.draft.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FaceRefs/description ` | ` "The faces, 1 to 1000." ` | ` "The faces, 1 to 4096." ` |
| ` /$defs/FaceRefs/maxItems ` | ` 1000 ` | ` 4096 ` |
| ` /description ` | ` "Tilt faces by an angle about where they meet a neutral plane, so the part comes out of its\nmould along the pull direction. One undo step." ` | ` "Draft faces so the part comes out of its mould along the pull direction. By default,\nfaces tilt about their intersection with the neutral plane. One undo step." ` |
| ` /properties/angle/description ` | ` "The draft angle." ` | ` "The draft angle. Added to the wall's own slope. Tangent draft measures it from the pull\ndirection instead, from 0° (the silhouette) up to but excluding 90°." ` |
| ` /properties/neutral/description ` | ` "The neutral plane: the faces keep their size where they cross it." ` | ` "The plane where tilted faces keep their size, or where a tangent draft ends." ` |
| ` /properties/pull/description ` | ` "The pull direction, [x, y, z]. Default: the neutral plane's normal." ` | ` "The pull direction, [x, y, z]. Defaults to the neutral plane's normal.\nTangent draft allows either direction perpendicular to that plane." ` |
| ` /properties/tangent ` | See value pair 7 | See value pair 7 |

#### Value pair 7: ` /properties/tangent `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Fill undercuts to the neutral plane with walls tangent to a sphere, an axial ring\ntorus or a transverse cylindrical face on a convex extrusion. Changing the angle moves the\nreflect lines where these walls start. Defaults to false.",
  "type": "boolean"
}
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
