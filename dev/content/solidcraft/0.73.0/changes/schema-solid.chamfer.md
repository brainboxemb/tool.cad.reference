{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.chamfer — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-solid.chamfer.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.chamfer.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ChamferCornerParam ` | See value pair 1 | See value pair 1 |
| ` /$defs/ChamferOverflowParam ` | See value pair 2 | See value pair 2 |
| ` /$defs/EdgeRefs/description ` | ` "The edges, 1 to 1000." ` | ` "The edges, 1 to 4096." ` |
| ` /$defs/EdgeRefs/maxItems ` | ` 1000 ` | ` 4096 ` |
| ` /properties/corner ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/ChamferCornerParam"}, {"type": "null"}]} ` |
| ` /properties/overflow ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/ChamferOverflowParam"}, {"type": "null"}]} ` |

#### Value pair 1: ` /$defs/ChamferCornerParam `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "How the chamfers close a corner where every edge meeting it is chamfered, such as a box corner with its three edges picked: mitre (the default; miter is an alias) runs the chamfer faces on until they meet in a point; chamfer cuts the corner itself off with a flat face through the points where the chamfers' edges cross (a triangle where three chamfers meet). Equal-distance chamfers only: not with `distance2` or `angle`. Matching ignores case.",
  "enum": [
    "mitre",
    "miter",
    "chamfer"
  ],
  "type": "string"
}
```

#### Value pair 2: ` /$defs/ChamferOverflowParam `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "What a chamfer bigger than a face beside its edge does at that face's far edge: roll_past (the default) cuts on past the edge at the same angle, also into the floor beside a low step; keep_edges runs the chamfer from its distance on the wider face to that far edge, so the edge and the face beyond it stay where they are and the chamfer is flatter or steeper than an equal one. Applies to one straight edge chamfered by equal distances; other chamfers cut past. The edge is kept only at the foot of a step: where the narrow face ends at an outside edge, such as the bottom of a plate, or where both faces beside the edge are narrower than the chamfer, it cuts past without a message. Matching ignores case.",
  "enum": [
    "keep_edges",
    "roll_past"
  ],
  "type": "string"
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
