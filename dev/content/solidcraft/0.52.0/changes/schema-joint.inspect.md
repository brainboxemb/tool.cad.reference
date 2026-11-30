{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "joint.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-joint.inspect.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/joint.inspect.md)

[Current command](../commands/joint.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/Reference/anyOf ` | ` [{"$ref": "#/$defs/FaceReference", "description": "A face."}, {"$ref": "#/$defs/EdgeReference", "description": "An edge."}] ` | ` [{"$ref": "#/$defs/FaceReference", "description": "A face."}, {"$ref": "#/$defs/EdgeReference", "description": "An edge."}, {"$ref": "#/$defs/SketchPointReference", "description": "A sketch point."}] ` |
| ` /$defs/ReferenceRole/oneOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/SketchPointReference ` | See value pair 3 | See value pair 3 |
| ` /$defs/Snap/description ` | See value pair 4 | See value pair 4 |
| ` /$defs/Snap/properties/a ` | **Not present** | ` {"properties": {"face": {"type": "string"}, "pick": {"items": {"type": "number"}, "maxItems": 3, "minItems": 3, "type": "array"}}, "required": ["pick", "face"], "type": "object"} ` |
| ` /$defs/Snap/properties/b ` | **Not present** | ` {"properties": {"face": {"type": "string"}, "pick": {"items": {"type": "number"}, "maxItems": 3, "minItems": 3, "type": "array"}}, "required": ["pick", "face"], "type": "object"} ` |
| ` /$defs/Snap/properties/point/anyOf ` | **Not present** | ` [{"items": {"type": "number"}, "maxItems": 3, "minItems": 3, "type": "array"}, {"type": "string"}] ` |
| ` /$defs/Snap/properties/point/items ` | ` {"type": "number"} ` | **Not present** |
| ` /$defs/Snap/properties/point/maxItems ` | ` 3 ` | **Not present** |
| ` /$defs/Snap/properties/point/minItems ` | ` 3 ` | **Not present** |
| ` /$defs/Snap/properties/point/type ` | ` "array" ` | **Not present** |
| ` /$defs/Snap/properties/sketch ` | **Not present** | ` {"minimum": 0, "type": "integer"} ` |
| ` /$defs/Snap/properties/snap ` | **Not present** | ` {"properties": {"type": {"enum": ["frame", "face_center", "circle_center", "edge", "point", "plane", "axis", "sketch_point"]}}, "required": ["type"], "type": "object"} ` |
| ` /$defs/Snap/properties/type/enum ` | ` ["frame", "face_center", "circle_center", "edge", "point"] ` | ` ["frame", "face_center", "circle_center", "edge", "point", "plane", "between_faces", "axis", "sketch_point"] ` |

#### Value pair 2: ` /$defs/ReferenceRole/oneOf `

**0.50.0**

```json
[
  {
    "const": "face",
    "description": "The face the origin is on.",
    "type": "string"
  },
  {
    "const": "end",
    "description": "A round origin's end face.",
    "type": "string"
  },
  {
    "const": "x",
    "description": "The face its x axis is taken from.",
    "type": "string"
  },
  {
    "const": "edge",
    "description": "The edge an edge origin is on.",
    "type": "string"
  },
  {
    "const": "corner",
    "description": "The edge that gives an edge origin's corner.",
    "type": "string"
  }
]
```

**0.52.0**

```json
[
  {
    "const": "face",
    "description": "The face the origin is on.",
    "type": "string"
  },
  {
    "const": "end",
    "description": "A round origin's end face.",
    "type": "string"
  },
  {
    "const": "x",
    "description": "The face its x axis is taken from.",
    "type": "string"
  },
  {
    "const": "edge",
    "description": "The edge an edge origin is on.",
    "type": "string"
  },
  {
    "const": "corner",
    "description": "The edge that gives an edge origin's corner.",
    "type": "string"
  },
  {
    "const": "sketch_point",
    "description": "The sketch point the origin is on.",
    "type": "string"
  }
]
```

#### Value pair 3: ` /$defs/SketchPointReference `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "A persistent sketch-point reference held by a joint origin (`Snap::SketchPoint`).",
  "properties": {
    "error": {
      "description": "Why the sketch is missing, when it is gone.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "point": {
      "description": "The point reference within the sketch (e.g. `c1.center`, `p1`, `origin`).",
      "type": "string"
    },
    "sketch": {
      "description": "The sketch feature id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "sketch_name": {
      "description": "The sketch feature name (empty if the sketch is gone).",
      "type": "string"
    }
  },
  "required": [
    "sketch",
    "sketch_name",
    "point"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/Snap/description `

**0.50.0**

```json
"Where a joint origin sits on its component's geometry, as saved: `type` is frame, face_center, circle_center, edge or point, with the keys that type holds: origin, pick, point, z or x as [x, y, z] (x may also be a face reference), face, end, edge and corner as persistent names, and for an edge origin its axis."
```

**0.52.0**

```json
"Where a joint origin sits on its component's geometry, as saved. For between_faces, a and b each hold a pick and a persistent face name, and optional snap holds the inner snap projected onto their midplane. For sketch_point, sketch is the sketch feature id and point is the point reference string. Points and directions are [x, y, z]."
```

Native metadata comparison only; runtime compatibility is not verified.
