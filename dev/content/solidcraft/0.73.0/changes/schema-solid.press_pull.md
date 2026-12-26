{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.press_pull — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-solid.press_pull.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.press_pull.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/EdgeRefs/description ` | ` "The edges, 1 to 1000." ` | ` "The edges, 1 to 4096." ` |
| ` /$defs/EdgeRefs/maxItems ` | ` 1000 ` | ` 4096 ` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/AppliedRadius/description ` | `` "The radius `fit: reduce` gave one edge." `` | ` "The radius applied to one edge." ` |
| ` /$defs/FeatureNotice/properties/contact/description ` | `` "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold)." `` | `` "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold)." `` |
| ` /$defs/FilletResult/description ` | `` "What `solid.fillet` returns: a feature command's reply, with the radii `fit: reduce` used." `` | `` "What `solid.fillet` returns: a feature command's reply, with any automatically chosen radii." `` |
| ` /$defs/FilletResult/properties/error ` | **Not present** | `` {"description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.", "type": ["string", "null"]} `` |
| ` /$defs/FilletResult/properties/ms/description ` | ` "How long the feature took to evaluate, in milliseconds." ` | `` "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since)." `` |
| ` /$defs/FilletResult/properties/picks ` | See value pair 6 | See value pair 6 |
| ` /$defs/FilletResult/properties/radii_applied/description ` | `` "With `fit: reduce` where it reduced the radius: each edge's radius." `` | ` "The radius of each edge in a full round or a reduced fillet." ` |
| ` /$defs/FilletResult/properties/radius_applied/description ` | `` "With `fit: reduce` where it reduced the radius: the smallest radius used." `` | `` "The automatic full round radius, or the smallest radius used by `fit: reduce` if reduced." `` |
| ` /$defs/PickedEdge ` | See value pair 9 | See value pair 9 |

#### Value pair 6: ` /$defs/FilletResult/properties/picks `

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

#### Value pair 9: ` /$defs/PickedEdge `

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

Native metadata comparison only; runtime compatibility is not verified.
