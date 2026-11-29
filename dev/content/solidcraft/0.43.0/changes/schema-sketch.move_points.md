{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "sketch.move_points — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-sketch.move_points.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/sketch.move_points.md)

[Current command](../commands/sketch.move_points.md)

## Input: introduced

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.42.0**

```json
null
```

**0.43.0**

```json
{
  "$defs": {
    "MoveOne": {
      "anyOf": [
        {
          "required": [
            "point"
          ]
        },
        {
          "required": [
            "near"
          ]
        }
      ],
      "description": "One point of the move: where it goes, and either its id or a position whose nearest sketch point is meant.",
      "properties": {
        "near": {
          "$ref": "#/$defs/Point2"
        },
        "point": {
          "description": "The point, by id (`p3`, `l1.end`, `origin`).",
          "type": "string"
        },
        "to": {
          "$ref": "#/$defs/Point2"
        }
      },
      "required": [
        "to"
      ],
      "type": "object"
    },
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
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
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
    },
    "SketchTarget": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "The sketch: its feature id or its name (default: the one being edited)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move several sketch points, each to its own target, in one edit (one undo step), and solve the\nsketch within its constraints: every point goes as far toward its target as they allow. A\npoint that parameters place is refused, naming them.",
  "properties": {
    "moves": {
      "description": "The points to move, each `{point | near, to}`.",
      "items": {
        "$ref": "#/$defs/MoveOne"
      },
      "minItems": 1,
      "type": "array"
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch. Default: the one being edited."
    },
    "tolerance": {
      "description": "How close a sketch point must be to `near` to be the one moved, mm (default 0.1).",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": 0.0,
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "moves"
  ],
  "title": "MovePointsParams",
  "type": "object"
}
```

## Output: introduced

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.42.0**

```json
null
```

**0.43.0**

```json
{
  "$defs": {
    "MovedPoint": {
      "description": "One point of a `sketch.move_points` reply: where it was asked to go and where it ended up.",
      "properties": {
        "at": {
          "description": "Where it is after the solve: [x, y]; null when the sketch no longer has the point.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "point": {
          "description": "The point's id; null when the sketch no longer has it.",
          "type": [
            "string",
            "null"
          ]
        },
        "reached": {
          "description": "Whether it reached `to` (constraints may stop it short of it).",
          "type": "boolean"
        },
        "to": {
          "description": "Where it was asked to go: [x, y].",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "point",
        "to",
        "at",
        "reached"
      ],
      "type": "object"
    },
    "SketchSolve": {
      "description": "The sketch's solve after an edit.",
      "properties": {
        "dof": {
          "description": "The degrees of freedom left.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "solved": {
          "description": "Whether the constraints solved, keeping the sketch's orientation.",
          "type": "boolean"
        }
      },
      "required": [
        "solved",
        "dof"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.move_points` returns.",
  "properties": {
    "moved": {
      "description": "The points it moved, in the order they were given.",
      "items": {
        "$ref": "#/$defs/MovedPoint"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "moved",
    "sketch"
  ],
  "title": "MovePointsResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
