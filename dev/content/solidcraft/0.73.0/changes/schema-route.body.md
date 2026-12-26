{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "route.body — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-route.body.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.body.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/corner_radius ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/corner_radius `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "For a route without lengths: the bend radius, in mm (above 0), at which the body rounds\nevery corner the route turns at and does not round itself, without changing the route.\nWhere that arc does not fit between a corner's neighbours, the corner is rounded as\nlarge as fits and the feature's warning names it. Not for a route with lengths, whose\nbody is the cable's solved shape. Default: none (such a corner is refused).",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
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
