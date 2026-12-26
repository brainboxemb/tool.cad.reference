{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "select.sharp_edges — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-select.sharp_edges.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/select.sharp_edges.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/convexity ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "EdgeConvexity": {
    "description": "Which side of a sharp edge the material is on.",
    "oneOf": [
      {
        "const": "convex",
        "description": "An outward corner: the faces' material is on the inside of the turn.",
        "type": "string"
      },
      {
        "const": "concave",
        "description": "An inward corner, where the faces meet in a valley.",
        "type": "string"
      },
      {
        "const": "any",
        "description": "Both (the default).",
        "type": "string"
      }
    ]
  }
}
```

#### Value pair 2: ` /properties/convexity `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/EdgeConvexity"
    },
    {
      "type": "null"
    }
  ],
  "description": "Which of the sharp edges: `convex` (an outward corner, the edges to break or round),\n`concave` (an inward corner, where faces meet in a valley) or `any`. Sharp edges that\ncannot be classified are in neither and are listed as `unclassified`. Default: any."
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /description ` | `` "What `select.set` returns." `` | `` "What `select.sharp_edges` returns: what `select.set` returns, and with a `convexity` the sharp\nedges it could not classify." `` |
| ` /properties/unclassified ` | See value pair 3 | See value pair 3 |
| ` /title ` | ` "SelectSetResult" ` | ` "SharpEdgesResult" ` |

#### Value pair 1: ` /$defs `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "UnclassifiedEdge": {
    "description": "A sharp edge `convexity` could not classify.",
    "properties": {
      "body": {
        "description": "The body it belongs to.",
        "type": "string"
      },
      "edge": {
        "description": "Its index, as `model.edges` lists it.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "body",
      "edge"
    ],
    "type": "object"
  }
}
```

#### Value pair 3: ` /properties/unclassified `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "With `convexity` `convex` or `concave`: the sharp edges the kernel could not classify as\noutward or inward (an edge that bounds no two distinct faces, such as a seam of one face or\nan edge of three or more, one whose adjacent faces cannot be evaluated or disagree, one\nwhose sampled stations are all smooth or reverse direction, or one whose query failed). They\nare in neither selection. Left out when there are none.",
  "items": {
    "$ref": "#/$defs/UnclassifiedEdge"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
