{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.constraint.equal — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.constraint.equal.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.constraint.equal.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/Constrained/properties/created ` | See value pair 1 | See value pair 1 |
| ` /anyOf ` | See value pair 2 | See value pair 2 |
| ` /properties/created ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/Constrained/properties/created `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
  "properties": {
    "constraints": {
      "description": "Constraint ids, dimensions not among them.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "curves": {
      "description": "Curve ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "dimensions": {
      "description": "Dimension ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "points": {
      "description": "Point ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "wires": {
      "description": "The ids of 3D curves, when the command made any.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "points",
    "curves",
    "constraints",
    "dimensions"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /anyOf `

**0.57.0**

```json
[
  {
    "$ref": "#/$defs/Constrained",
    "description": "`a` and `b`: one Equal constraint."
  },
  {
    "description": "`curves`: an Equal constraint from the first curve to each other one (a pair that was\nalready equal is left out).",
    "properties": {
      "constraints": {
        "description": "The constraints added.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "constraints",
      "sketch"
    ],
    "type": "object"
  }
]
```

**0.61.0**

```json
[
  {
    "$ref": "#/$defs/Constrained",
    "description": "`a` and `b`: one Equal constraint."
  },
  {
    "description": "`curves`: an Equal constraint from the first curve to each other one (a pair that was\nalready equal is left out).",
    "properties": {
      "constraints": {
        "description": "The constraints added.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "created": {
        "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
        "properties": {
          "constraints": {
            "description": "Constraint ids, dimensions not among them.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "curves": {
            "description": "Curve ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "dimensions": {
            "description": "Dimension ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "points": {
            "description": "Point ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "wires": {
            "description": "The ids of 3D curves, when the command made any.",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "points",
          "curves",
          "constraints",
          "dimensions"
        ],
        "type": "object"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "constraints",
      "sketch"
    ],
    "type": "object"
  }
]
```

#### Value pair 3: ` /properties/created `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
  "properties": {
    "constraints": {
      "description": "Constraint ids, dimensions not among them.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "curves": {
      "description": "Curve ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "dimensions": {
      "description": "Dimension ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "points": {
      "description": "Point ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "wires": {
      "description": "The ids of 3D curves, when the command made any.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "points",
    "curves",
    "constraints",
    "dimensions"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
