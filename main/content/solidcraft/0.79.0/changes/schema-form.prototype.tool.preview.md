{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "form.prototype.tool.preview — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-form.prototype.tool.preview.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.tool.preview.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/EditCurve ` | See value pair 1 | See value pair 1 |
| ` /properties/edit_curve ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/EditCurve"}, {"type": "null"}]} ` |

#### Value pair 1: ` /$defs/EditCurve `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "edges": {
      "description": "The chain: edges of the Form as [a, b] point IDs that join end to end, in any order. An\nopen chain or a closed one (a ring).",
      "items": {
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "handles": {
      "description": "How many handles the curve has: 2 to 16 on an open chain, 3 to 16 on a closed one, and at\nmost as many as the chain has points. Omitted: the count of `positions`, else 5 on an\nopen chain and 6 on a closed one, or the chain's points when it has fewer. On a chain\nthat is its own image under the Form's symmetry: an even count where no point stays in\nplace, a multiple of the sectors on a ring around the axis; omitted, the nearest count\nthat has such places.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "on_curve": {
      "default": false,
      "description": "Put the points onto the curve, each at its place along the chain, which evens the chain\nout. Omitted or false: each point keeps its offset from the curve and moves by as much\nas the curve has moved at its place since it was fitted, so the fitted curve moves\nnothing.",
      "type": "boolean"
    },
    "points": {
      "$ref": "#/$defs/ProjectionPoints",
      "description": "`surface` (the curve carries points of the evaluated Form) or `control` (cage points)."
    },
    "positions": {
      "description": "Where the handles are (mm), one for each, in the chain's order as the reply's\n`edit_curve.handles` gives them. Omitted: the handles that bring the curve nearest the\nchain as it is.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "required": [
    "edges"
  ],
  "type": "object"
}
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/EditCurveReply ` | See value pair 1 | See value pair 1 |
| ` /properties/edit_curve ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/EditCurveReply"}, {"type": "null"}], "description": "The curve of Edit by Curve, in its own reply and in its preview's: its handles, the\nchain's points in order and the curve to draw."} ` |
| ` /properties/spun_edges ` | **Not present** | ` {"description": "Where the edges turned by Spin Edge went, in the order they were given.", "items": {"items": {"format": "uint", "minimum": 0, "type": "integer"}, "maxItems": 2, "minItems": 2, "type": "array"}, "type": ["array", "null"]} ` |

#### Value pair 1: ` /$defs/EditCurveReply `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "The curve of Edit by Curve: `edit_curve` in the reply of `form.prototype.edit_curve` and of\nits preview.",
  "properties": {
    "closed": {
      "description": "The chain goes on from its last point to its first.",
      "type": "boolean"
    },
    "curve": {
      "description": "The curve as a polyline (mm), from the first handle; a closed curve ends where it begins.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "handles": {
      "description": "The handles the curve passes through (mm), in the chain's order.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": "array"
    },
    "held": {
      "description": "Points of the chain that the curve does not move: frozen points and the fixed rim of a\nForm Surface. A frozen point keeps its control point, as in every edit; the surface there\nstill follows the points moved beside it, with `points: surface` too.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "stations": {
      "description": "For each handle, the index in `vertices` of the point whose place along the chain it has.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "vertices": {
      "description": "The chain's points in order, by ID.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "vertices",
    "closed",
    "handles",
    "stations",
    "curve",
    "held"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
