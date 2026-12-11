{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.options — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.options.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.options.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/SketchSolve/properties/planar_dof/description ` | ` "For a sketch with drawn 3D curves: the planar sketch's own degrees of freedom." ` | ` "For a sketch with drawn 3D curves, or with infinite lines whose points slide along\nthem: the planar sketch's own degrees of freedom, each such point's slide counted (#28843)." ` |
| ` /anyOf ` | See value pair 2 | See value pair 2 |
| ` /properties/created ` | See value pair 3 | See value pair 3 |

#### Value pair 2: ` /anyOf `

**0.57.0**

```json
[
  {
    "description": "No option was given: only read.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "options": {
        "$ref": "#/$defs/SketchOptions",
        "description": "All the options."
      }
    },
    "required": [
      "options"
    ],
    "type": "object"
  },
  {
    "description": "Options were given: set.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "options": {
        "$ref": "#/$defs/SketchOptions",
        "description": "All the options, after the change."
      },
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SketchSolve"
          },
          {
            "type": "null"
          }
        ],
        "description": "The sketch's solve; null when it was not solved again."
      }
    },
    "required": [
      "options",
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
    "description": "No option was given: only read.",
    "properties": {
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
      "options": {
        "$ref": "#/$defs/SketchOptions",
        "description": "All the options."
      }
    },
    "required": [
      "options"
    ],
    "type": "object"
  },
  {
    "description": "Options were given: set.",
    "properties": {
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
      "options": {
        "$ref": "#/$defs/SketchOptions",
        "description": "All the options, after the change."
      },
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SketchSolve"
          },
          {
            "type": "null"
          }
        ],
        "description": "The sketch's solve; null when it was not solved again."
      }
    },
    "required": [
      "options",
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
