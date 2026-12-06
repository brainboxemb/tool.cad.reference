{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "solid.fillet — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-solid.fillet.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/solid.fillet.md)

[Current command](../commands/solid.fillet.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/FaceRef ` | See value pair 1 | See value pair 1 |
| ` /$defs/FaceRefs ` | **Not present** | ` {"description": "The faces, 1 to 1000.", "items": {"$ref": "#/$defs/FaceRef"}, "maxItems": 1000, "minItems": 1, "type": "array"} ` |
| ` /$defs/FilletFitParam/description ` | See value pair 3 | See value pair 3 |
| ` /$defs/FilletTypeParam/description ` | See value pair 4 | See value pair 4 |
| ` /$defs/FilletTypeParam/enum ` | ` ["constant", "rolling_ball", "chord", "chord_length", "curvature", "g2", "variable", "spline"] ` | ` ["constant", "rolling_ball", "chord", "chord_length", "curvature", "g2", "variable", "spline", "two_distance"] ` |
| ` /anyOf ` | **Not present** | ` [{"required": ["faces"]}, {"required": ["edges"]}] ` |
| ` /description ` | `` "Round edges of a body: a constant radius by default, or a chord, a curvature-continuous\nsection or a radius varying along each edge (`type`)." `` | `` "Round edges of a body: a constant radius by default, or a chord, a curvature-continuous\nsection, two face setbacks or a radius varying along each edge (`type`)." `` |
| ` /else ` | **Not present** | ` {"required": ["radius"]} ` |
| ` /if ` | **Not present** | ` {"properties": {"type": {"pattern": "^[tT][wW][oO]_[dD][iI][sS][tT][aA][nN][cC][eE]$"}}, "required": ["type"]} ` |
| ` /properties/distance ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "`type: two_distance`: the setback on the more upward-facing face."} `` |
| ` /properties/distance2 ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "`type: two_distance`: the setback on the other face."} `` |
| ` /properties/edges/$ref ` | ` "#/$defs/EdgeRefs" ` | **Not present** |
| ` /properties/edges/anyOf ` | **Not present** | ` [{"$ref": "#/$defs/EdgeRefs"}, {"type": "null"}] ` |
| ` /properties/faces ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FaceRefs"}, {"type": "null"}], "description": "Faces whose boundary edges are found again on replay."} ` |
| ` /properties/flip ` | **Not present** | `` {"default": null, "description": "`type: two_distance`: swap which face gets each distance.", "type": ["boolean", "null"]} `` |
| ` /properties/radius/$ref ` | ` "#/$defs/LengthExpr" ` | **Not present** |
| ` /properties/radius/anyOf ` | **Not present** | ` [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}] ` |
| ` /required ` | ` ["edges", "radius"] ` | **Not present** |
| ` /then ` | **Not present** | ` {"required": ["distance", "distance2"]} ` |

#### Value pair 1: ` /$defs/FaceRef `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/Point3"
    },
    {
      "properties": {
        "point": {
          "$ref": "#/$defs/Point3"
        }
      },
      "required": [
        "point"
      ],
      "type": "object"
    },
    {
      "maxLength": 512,
      "minLength": 1,
      "type": "string"
    }
  ],
  "description": "A face: a point in mm on it ([x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}), or its name as model.faces lists it (at most 512 bytes of UTF-8)."
}
```

#### Value pair 3: ` /$defs/FilletFitParam/description `

**0.54.1**

```json
"What a radius too large for the geometry around the edges does: exact (the default) refuses it naming the largest that fits, reduce reduces it where it doesn't fit, taper follows the room along straight edges between planar faces, keep_edge rounds a concave edge whose wall is lower than the radius with a round tangent to the floor only that ends on the wall's top edge (the top face and its edge stay as they are; the wall must be flat with a straight top edge parallel to the edge, its ends square to the edge or upright faces bounding the floor; other edges are rounded as usual). reduce, taper and keep_edge take type: constant. Matching ignores case."
```

**0.56.0**

```json
"What a radius too large for the geometry around the edges does: exact (the default) refuses it naming the largest that fits, reduce reduces it where it doesn't fit, taper follows the room along straight edges between planar faces; keep_edge is kept for older scripts and is the same as exact. reduce and taper take type: constant. Matching ignores case."
```

#### Value pair 4: ` /$defs/FilletTypeParam/description `

**0.54.1**

```json
"The round's section: constant (the default; rolling_ball is an alias), chord (`radius` is the width across; alias chord_length), curvature (alias g2: curvature-continuous between planar faces along straight edges, `radius` the equivalent circular setback), variable (`radius` at the end nearest `start`, `radius2` at the other) or spline (the radius a clamped B-spline from `start`: `radius`, then `radii`, over `knots`). Matching ignores case."
```

**0.56.0**

```json
"The round's section: constant (the default; rolling_ball is an alias), chord (`radius` is the width across; alias chord_length), curvature (alias g2: curvature-continuous between planar faces along straight edges, `radius` the equivalent circular setback), variable (`radius` at the end nearest `start`, `radius2` at the other) two_distance (a tangent conic between `distance` and `distance2`), or spline (the radius a clamped B-spline from `start`: `radius`, then `radii`, over `knots`). Matching ignores case."
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/note ` | **Not present** | ` {"description": "An informational message when a hole's start moved to the first face.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
