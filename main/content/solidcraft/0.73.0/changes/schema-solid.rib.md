{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.rib — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-solid.rib.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.rib.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/AngleExpr ` | See value pair 1 | See value pair 1 |
| ` /$defs/AxisDir ` | See value pair 2 | See value pair 2 |
| ` /$defs/Direction3 ` | See value pair 3 | See value pair 3 |
| ` /$defs/RibOperationParam ` | **Not present** | ` {"description": "Join the walls to the part (join, the default) or keep the fitted walls separate (new).", "enum": ["join", "new"], "type": "string"} ` |
| ` /description ` | See value pair 5 | See value pair 5 |
| ` /properties/copies_keep_side ` | See value pair 6 | See value pair 6 |
| ` /properties/draft ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/AngleExpr"}, {"type": "null"}], "description": "Angle on each wall face. Positive narrows the wall along the pull. Default: zero."} ` |
| ` /properties/operation ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/RibOperationParam"}, {"type": "null"}]} ` |
| ` /properties/pull ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/AxisDir"}, {"type": "null"}], "description": "Draft pull direction (X, Y, Z or a vector). By default it points against the growth."} ` |

#### Value pair 1: ` /$defs/AngleExpr `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    },
    {
      "maxLength": 4096,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    }
  ],
  "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
}
```

#### Value pair 2: ` /$defs/AxisDir `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    {
      "$ref": "#/$defs/Direction3"
    }
  ],
  "description": "An axis: X, Y or Z (any case), or a direction [x, y, z] that isn't zero."
}
```

#### Value pair 3: ` /$defs/Direction3 `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "y": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "z": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        }
      },
      "required": [
        "x",
        "y",
        "z"
      ],
      "type": "object"
    }
  ],
  "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
}
```

#### Value pair 5: ` /description `

**0.61.0**

```json
"Add a rib or a web, thin walls from open sketch curves grown until they meet the part. A rib\n(`solid.rib`) is one wall along a chain of curves, in order; a web (`solid.web`) is one wall\nalong each curve. It joins the part. One undo step."
```

**0.73.0**

```json
"Add a rib or a web, thin walls from open sketch curves grown until they meet the part. A rib\n(`solid.rib`) is one wall along a chain of curves, in order; a web (`solid.web`) is one wall\nalong each curve. It joins the part by default. One undo step."
```

#### Value pair 6: ` /properties/copies_keep_side `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "Default true: with `direction: normal`, a mirrored or patterned copy of a one-sided wall\ngrows to the side of the sketch the wall itself took. False: each copy decides again, as\nribs saved before it keep.",
  "type": [
    "boolean",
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
