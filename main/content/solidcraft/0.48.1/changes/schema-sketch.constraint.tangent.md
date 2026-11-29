{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.constraint.tangent — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.constraint.tangent.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.constraint.tangent.md)

[Current command](../commands/sketch.constraint.tangent.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/Constrained/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /anyOf ` | See value pair 2 | See value pair 2 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 2: ` /anyOf `

**0.45.0**

```json
[
  {
    "$ref": "#/$defs/Constrained",
    "description": "Two curves: one Tangent constraint."
  },
  {
    "description": "A curve's end point for `a` or `b` (#12092): the end now lies on the other curve (a\npoint-on-curve or, for two end points, a coincident constraint, left out when the end was\nalready there) and its curve is tangent there.",
    "properties": {
      "constraint": {
        "description": "The Tangent constraint.",
        "type": "string"
      },
      "constraints": {
        "description": "Every constraint added, the Tangent last.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "determined_by": {
        "description": "With `redundant`: the constraints that determine the Tangent, as \"id (Name)\".",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "redundant": {
        "description": "`true` when they already held and other constraints already determined them: they are\nkept, shown as redundant (not when `if_redundant` is `refuse`, which refuses the call\ninstead). Absent otherwise.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "constraint",
      "constraints",
      "sketch"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "$ref": "#/$defs/Constrained",
    "description": "Two curves: one Tangent constraint."
  },
  {
    "description": "A curve's end point for `a` or `b` (#12092): the end now lies on the other curve (a\npoint-on-curve or, for two end points, a coincident constraint, left out when the end was\nalready there) and its curve is tangent there.",
    "properties": {
      "constraint": {
        "description": "The Tangent constraint.",
        "type": "string"
      },
      "constraints": {
        "description": "Every constraint added, the Tangent last.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "determined_by": {
        "description": "With `redundant`: the constraints that determine the Tangent, as \"id (Name)\".",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "redundant": {
        "description": "`true` when they already held and other constraints already determined them: they are\nkept, shown as redundant (not when `if_redundant` is `refuse`, which refuses the call\ninstead). Absent otherwise.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "constraint",
      "constraints",
      "sketch"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
