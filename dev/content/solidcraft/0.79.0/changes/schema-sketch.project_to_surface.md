{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.project_to_surface — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-sketch.project_to_surface.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.project_to_surface.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/SurfaceDirectionParam/description ` | See value pair 1 | See value pair 1 |
| ` /$defs/SurfaceDirectionParam/pattern ` | ` "^([sS][kK][eE][tT][cC][hH]\|[cC][uU][rR][vV][eE])$" ` | ` "^([sS][kK][eE][tT][cC][hH]\|[cC][uU][rR][vV][eE]\|[fF][aA][cC][eE]_[nN][oO][rR][mM][aA][lL])$" ` |
| ` /$defs/TargetFaces ` | See value pair 3 | See value pair 3 |
| ` /anyOf ` | **Not present** | ` [{"required": ["face"]}, {"required": ["faces"]}] ` |
| ` /description ` | ` "Project curves of other sketches along the active sketch's normal onto a face of the model,\nas linked 3D curves. One undo step." ` | ` "Project curves of other sketches along the active sketch's normal onto one or more faces of\nthe model, as linked 3D curves. One undo step." ` |
| ` /properties/direction/description ` | See value pair 6 | See value pair 6 |
| ` /properties/face/description ` | ` "A point [x, y, z] in mm on the target face." ` | `` "A point [x, y, z] in mm on the target face. Needed unless `faces` is given." `` |
| ` /properties/faces ` | See value pair 8 | See value pair 8 |
| ` /required ` | ` ["curves", "face"] ` | ` ["curves"] ` |

#### Value pair 1: ` /$defs/SurfaceDirectionParam/description `

**0.77.0**

```json
"sketch (any case, the default): along the active sketch's normal; curve: along the normal of the sketch each curve is drawn in."
```

**0.79.0**

```json
"sketch (any case, the default): along the active sketch's normal; curve: along the normal of the sketch each curve is drawn in; face_normal: square to the face, each point to its nearest point on the face's surface (a solid's or a surface's face)."
```

#### Value pair 3: ` /$defs/TargetFaces `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "From 1 to 100 faces, each {\"face\": [x, y, z] in mm on it, \"body\": its body's name, optional}. Give one point on each face.",
  "items": {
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
  },
  "maxItems": 100,
  "minItems": 1,
  "type": "array"
}
```

#### Value pair 6: ` /properties/direction/description `

**0.77.0**

```json
"Which normal the curves are projected along: `sketch` (default), the active sketch's;\n`curve`, that of the sketch each curve is drawn in."
```

**0.79.0**

```json
"Which normal the curves are projected along: `sketch` (default), the active sketch's;\n`curve`, that of the sketch each curve is drawn in (refused for a 3D curve, which is drawn\nin no plane); `face_normal`, the face's own, each point going to its nearest point on the\nface's surface."
```

#### Value pair 8: ` /properties/faces `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/TargetFaces"
    },
    {
      "type": "null"
    }
  ],
  "description": "Further faces to project onto in the same step, or all of them: each curve gets its piece on\neach face it runs over, so a curve can cross from one face to the next. At most 1000 curves\ntimes faces."
}
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/links/description ` | ` "One link for each curve that lands on the face, in order." ` | ` "One link for each curve and each face it lands on: curve by curve, in the order of the faces." ` |
| ` /properties/skipped/description ` | ` "The curves that miss the face (beside it, seen along the direction), left out, each with\nthe reason." ` | ` "The curves that miss every face (beside it, seen along the direction), left out, each with\nthe reason." ` |

Native metadata comparison only; runtime compatibility is not verified.
