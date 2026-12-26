{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.extend — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-surface.extend.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.extend.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/extend_target ` | See value pair 1 | See value pair 1 |
| ` /properties/mode/description ` | See value pair 2 | See value pair 2 |
| ` /properties/up_to/anyOf ` | See value pair 3 | See value pair 3 |
| ` /properties/up_to/description ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /properties/extend_target `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "With `up_to` a whole body: the faces of that body the extension stops on grow too, their\nsurfaces continued, so the two meet all along the extension's far end (a surface body's\nfaces only). Default: false, the body left as it is.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 2: ` /properties/mode/description `

**0.61.0**

```json
"How the surface continues: natural, the surface itself continued; tangent, tangent to it across the edge (G1); curvature, keeping its curvature across the edge too (G2); law, a ruled strip built from the picked edges themselves (one chain; trimmed edges too) leaving them at `angle` to the surface. Default: natural."
```

**0.73.0**

```json
"How the surface continues: natural, the surface itself continued; tangent, tangent to it across the edge (G1); curvature, keeping its curvature across the edge too (G2) (natural, tangent and curvature extend a trimmed edge of a curved face too, growing its trim across the surface); law, a ruled strip built from the picked edges themselves (one chain; trimmed edges too) leaving them at `angle` to the surface. Default: natural."
```

#### Value pair 3: ` /properties/up_to/anyOf `

**0.61.0**

```json
[
  {
    "const": "bounds"
  },
  {
    "additionalProperties": false,
    "properties": {
      "body": {
        "description": "The body, by name.",
        "type": "string"
      },
      "point": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "body",
      "point"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "body": {
        "description": "The body, by name.",
        "type": "string"
      }
    },
    "required": [
      "body"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/Plane"
  }
]
```

**0.73.0**

```json
[
  {
    "const": "bounds"
  },
  {
    "const": "each_other"
  },
  {
    "additionalProperties": false,
    "properties": {
      "body": {
        "description": "The body, by name.",
        "type": "string"
      },
      "point": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "body",
      "point"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "properties": {
      "body": {
        "description": "The body, by name.",
        "type": "string"
      }
    },
    "required": [
      "body"
    ],
    "type": "object"
  },
  {
    "$ref": "#/$defs/Plane"
  }
]
```

#### Value pair 4: ` /properties/up_to/description `

**0.61.0**

```json
"Extend up to this instead of by `distance`: `bounds`, back to the surface's own bounds (natural mode only); a face, its surface extended; a whole body, where the surface first runs into any of its faces (natural or law mode: a law strip stops there); or a plane."
```

**0.73.0**

```json
"Extend up to this instead of by `distance`: `bounds`, back to the surface's own bounds (natural mode only); `each_other`, two faces extended at each other (`edges` picks exactly two edges, the end edge of each of two faces at a corner they share, such as two law strips off a base's two edges at its corner: each face is continued in its own surface past its edge until it reaches the other's surface, both are cut where they meet and sewn, the joint running from the corner up to the shorter face's top and the taller keeping its part above it; natural, tangent or curvature mode, not law; refused with the reason when they don't meet past their end edges); a face, its surface extended; a whole body, where the surface first runs into any of its faces (natural or law mode: a law strip stops there; where the body is smaller than the extension, the surfaces of the faces it meets first are extended for the cut); or a plane."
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
