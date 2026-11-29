{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.constraint.coincident — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.constraint.coincident.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.constraint.coincident.md)

[Current command](../commands/sketch.constraint.coincident.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/CoincidentOperand/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/CoincidentOperand/description ` | ` "A sketch point, curve or axis by its id, a model edge or vertex (projected into the sketch first), or a line's middle {\"midpoint\": line_id}." ` | ` "A sketch point, curve or axis by its id, a model edge or vertex (projected into the sketch first), or a line's middle {\"midpoint\": line_id} or a model edge's middle {\"midpoint\": {\"edge\": [x, y, z], \"body\"?}}." ` |
| ` /description ` | ` "Make two points coincident, put a point on a curve or a sketch axis, join the closest ends of\ntwo lines, or put one circle or arc on another (concentric and equal)." ` | ` "Make two points coincident, put a point on a curve or a sketch axis, make two lines collinear,\nor put one circle or arc on another (concentric and equal)." ` |
| ` /properties/b/description ` | `` "The other one, as `a`. Two lines join their closest ends; two circles or arcs make the\nsecond lie on the first." `` | `` "The other one, as `a`. Two lines become collinear; two circles or arcs make the\nsecond lie on the first." `` |

#### Value pair 1: ` /$defs/CoincidentOperand/anyOf `

**0.43.0**

```json
[
  {
    "type": "string"
  },
  {
    "anyOf": [
      {
        "required": [
          "edge"
        ]
      },
      {
        "required": [
          "vertex"
        ]
      }
    ],
    "properties": {
      "body": {
        "type": "string"
      },
      "edge": {
        "$ref": "#/$defs/Point3"
      },
      "vertex": {
        "$ref": "#/$defs/Point3"
      }
    },
    "type": "object"
  },
  {
    "properties": {
      "midpoint": {
        "type": "string"
      }
    },
    "required": [
      "midpoint"
    ],
    "type": "object"
  }
]
```

**0.45.0**

```json
[
  {
    "type": "string"
  },
  {
    "anyOf": [
      {
        "required": [
          "edge"
        ]
      },
      {
        "required": [
          "vertex"
        ]
      }
    ],
    "properties": {
      "body": {
        "type": "string"
      },
      "edge": {
        "$ref": "#/$defs/Point3"
      },
      "vertex": {
        "$ref": "#/$defs/Point3"
      }
    },
    "type": "object"
  },
  {
    "properties": {
      "midpoint": {
        "type": "string"
      }
    },
    "required": [
      "midpoint"
    ],
    "type": "object"
  },
  {
    "properties": {
      "midpoint": {
        "properties": {
          "body": {
            "type": "string"
          },
          "edge": {
            "$ref": "#/$defs/Point3"
          }
        },
        "required": [
          "edge"
        ],
        "type": "object"
      }
    },
    "required": [
      "midpoint"
    ],
    "type": "object"
  }
]
```

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /anyOf `

**0.43.0**

```json
[
  {
    "$ref": "#/$defs/Constrained",
    "description": "A coincident (or point-on-curve) constraint was added."
  },
  {
    "description": "The two points (or two lines' closest ends) were already coincident: nothing was added.",
    "properties": {
      "constraint": {
        "description": "The constraint that already joins them.",
        "type": "string"
      },
      "existing": {
        "description": "Always `true`.",
        "type": "boolean"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "constraint",
      "existing",
      "sketch"
    ],
    "type": "object"
  },
  {
    "description": "Two circles or arcs: the second now lies on the first (a Concentric and an Equal\nconstraint; one of them is left out when it was already there).",
    "properties": {
      "constraint": {
        "description": "The first constraint added.",
        "type": "string"
      },
      "constraints": {
        "description": "Every constraint added.",
        "items": {
          "type": "string"
        },
        "type": "array"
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

**0.45.0**

```json
[
  {
    "$ref": "#/$defs/Constrained",
    "description": "A coincident (or point-on-curve) constraint was added."
  },
  {
    "description": "The two points were already coincident, or the two lines already collinear: nothing was added.",
    "properties": {
      "constraint": {
        "description": "The constraint that already joins them.",
        "type": "string"
      },
      "existing": {
        "description": "Always `true`.",
        "type": "boolean"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "constraint",
      "existing",
      "sketch"
    ],
    "type": "object"
  },
  {
    "description": "Two circles or arcs: the second now lies on the first (a Concentric and an Equal\nconstraint; one of them is left out when it was already there).",
    "properties": {
      "constraint": {
        "description": "The first constraint added.",
        "type": "string"
      },
      "constraints": {
        "description": "Every constraint added.",
        "items": {
          "type": "string"
        },
        "type": "array"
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
