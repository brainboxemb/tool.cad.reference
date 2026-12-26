{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.fillet — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-solid.fillet.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.fillet.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/EdgeRefs/description ` | ` "The edges, 1 to 1000." ` | ` "The edges, 1 to 4096." ` |
| ` /$defs/EdgeRefs/maxItems ` | ` 1000 ` | ` 4096 ` |
| ` /$defs/FaceRefs/description ` | ` "The faces, 1 to 1000." ` | ` "The faces, 1 to 4096." ` |
| ` /$defs/FaceRefs/maxItems ` | ` 1000 ` | ` 4096 ` |
| ` /$defs/FilletOverflowParam ` | See value pair 5 | See value pair 5 |
| ` /$defs/FilletTypeParam/description ` | See value pair 6 | See value pair 6 |
| ` /$defs/FilletTypeParam/enum ` | ` ["constant", "rolling_ball", "chord", "chord_length", "curvature", "g2", "variable", "spline", "two_distance"] ` | ` ["constant", "rolling_ball", "chord", "chord_length", "curvature", "g2", "variable", "spline", "two_distance", "full_round"] ` |
| ` /anyOf ` | ` [{"required": ["faces"]}, {"required": ["edges"]}] ` | ` [{"required": ["faces"]}, {"required": ["edges"]}, {"required": ["between_faces"]}] ` |
| ` /else/else ` | **Not present** | ` {"required": ["radius"]} ` |
| ` /else/if ` | **Not present** | ` {"properties": {"type": {"pattern": "^[fF][uU][lL][lL]_[rR][oO][uU][nN][dD]$"}}, "required": ["type"]} ` |
| ` /else/required ` | ` ["radius"] ` | **Not present** |
| ` /else/then ` | See value pair 12 | See value pair 12 |
| ` /not ` | **Not present** | ` {"anyOf": [{"required": ["faces"]}, {"required": ["edges"]}, {"required": ["edge_radii"]}], "required": ["between_faces"]} ` |
| ` /properties/between_faces ` | See value pair 14 | See value pair 14 |
| ` /properties/faces/description ` | ` "Faces whose boundary edges are found again on replay." ` | `` "With `type: full_round`, pick three flat faces of one prism in order. Pick a side,\nthe end to round and the parallel side. Other types round each face's eligible boundary\nedges, found again on replay." `` |
| ` /properties/overflow ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FilletOverflowParam"}, {"type": "null"}]} ` |
| ` /properties/radius/description ` | `` "The radius; the chord's width with `type: chord`, the equivalent circular setback with\n`type: curvature`, the start radius with `type: variable` or `spline`." `` | `` "The radius; the chord's width with `type: chord`, the equivalent circular setback with\n`type: curvature`, the start radius with `type: variable` or `spline`. Omit for a full round." `` |
| ` /properties/tangent_chain/description ` | ` "Round each picked edge's tangent chain with it. Default: true; false rounds exactly the\npicked edges." ` | `` "Round each picked edge's tangent chain with it. Defaults to true except with `between_faces`,\nwhich rounds exactly the shared edges." `` |

#### Value pair 5: ` /$defs/FilletOverflowParam `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "What a round bigger than a face beside its edge does at that face's far edge: keep_edges (the default for a new fillet) ends the round on that edge, so the edge and the face beyond it stay where they are; roll_past rolls the round past the edge on the face continued and swallows it, as fillets were built before the option (and as a fillet in a design saved without it rebuilds). Applies to a lone constant round; other fillets roll past. Matching ignores case.",
  "enum": [
    "keep_edges",
    "roll_past"
  ],
  "type": "string"
}
```

#### Value pair 6: ` /$defs/FilletTypeParam/description `

**0.61.0**

```json
"The round's section: constant (the default; rolling_ball is an alias), chord (`radius` is the width across; alias chord_length), curvature (alias g2: curvature-continuous between planar faces along straight edges, `radius` the equivalent circular setback), variable (`radius` at the end nearest `start`, `radius2` at the other) two_distance (a tangent conic between `distance` and `distance2`), or spline (the radius a clamped B-spline from `start`: `radius`, then `radii`, over `knots`). Matching ignores case."
```

**0.73.0**

```json
"The round's section: constant (the default; rolling_ball is an alias), chord (`radius` is the width across; alias chord_length), curvature (alias g2: matches the curvature of both faces, including along a closed spline edge or between lofted spline faces, `radius` sets the equivalent circular setback), full_round (three planes, automatic radius), variable (`radius` at the end nearest `start`, `radius2` at the other), two_distance (a tangent conic between `distance` and `distance2`), or spline (the radius a clamped B-spline from `start`: `radius`, then `radii`, over `knots`). Matching ignores case."
```

#### Value pair 12: ` /else/then `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "not": {
    "anyOf": [
      {
        "required": [
          "edges"
        ]
      },
      {
        "required": [
          "between_faces"
        ]
      },
      {
        "required": [
          "radius"
        ]
      },
      {
        "required": [
          "distance"
        ]
      },
      {
        "required": [
          "distance2"
        ]
      },
      {
        "required": [
          "flip"
        ]
      },
      {
        "required": [
          "tangent_chain"
        ]
      },
      {
        "required": [
          "edge_radii"
        ]
      },
      {
        "required": [
          "radius2"
        ]
      },
      {
        "required": [
          "start"
        ]
      },
      {
        "required": [
          "mid"
        ]
      },
      {
        "required": [
          "smooth"
        ]
      },
      {
        "required": [
          "radii"
        ]
      },
      {
        "required": [
          "knots"
        ]
      },
      {
        "required": [
          "fit"
        ]
      },
      {
        "required": [
          "corner"
        ]
      },
      {
        "required": [
          "setbacks"
        ]
      },
      {
        "required": [
          "turn"
        ]
      },
      {
        "required": [
          "overflow"
        ]
      }
    ]
  },
  "properties": {
    "faces": {
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "faces"
  ]
}
```

#### Value pair 14: ` /properties/between_faces `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Round only the edges shared by two adjacent faces on one solid. Saves the edges.\nOmit `faces`, `edges` and `edge_radii`. Tangent propagation must be off.",
  "items": {
    "$ref": "#/$defs/FaceRef"
  },
  "maxItems": 2,
  "minItems": 2,
  "type": [
    "array",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/AppliedRadius/description ` | `` "The radius `fit: reduce` gave one edge." `` | ` "The radius applied to one edge." ` |
| ` /$defs/FeatureNotice/properties/contact/description ` | `` "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold)." `` | `` "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold)." `` |
| ` /$defs/PickedEdge ` | See value pair 3 | See value pair 3 |
| ` /description ` | `` "What `solid.fillet` returns: a feature command's reply, with the radii `fit: reduce` used." `` | `` "What `solid.fillet` returns: a feature command's reply, with any automatically chosen radii." `` |
| ` /properties/error ` | **Not present** | `` {"description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.", "type": ["string", "null"]} `` |
| ` /properties/ms/description ` | ` "How long the feature took to evaluate, in milliseconds." ` | `` "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since)." `` |
| ` /properties/picks ` | See value pair 7 | See value pair 7 |
| ` /properties/radii_applied/description ` | `` "With `fit: reduce` where it reduced the radius: each edge's radius." `` | ` "The radius of each edge in a full round or a reduced fillet." ` |
| ` /properties/radius_applied/description ` | `` "With `fit: reduce` where it reduced the radius: the smallest radius used." `` | `` "The automatic full round radius, or the smallest radius used by `fit: reduce` if reduced." `` |

#### Value pair 3: ` /$defs/PickedEdge `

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

#### Value pair 7: ` /properties/picks `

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
