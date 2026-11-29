{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.inspect.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.inspect.md)

[Current command](../commands/sketch.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/PointFixedBy/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SketchConstraint/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SketchCurve/oneOf ` | See value pair 3 | See value pair 3 |
| ` /$defs/SketchCurve/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SketchPlaneReply/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SketchPoint/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SketchProfile/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SketchWire/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SplineTangentHandle/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/WireArcInfo/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 3: ` /$defs/SketchCurve/oneOf `

**0.45.0**

```json
[
  {
    "properties": {
      "end": {
        "type": "string"
      },
      "end_at": {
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
      "start": {
        "type": "string"
      },
      "start_at": {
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
      "type": {
        "const": "line",
        "type": "string"
      }
    },
    "required": [
      "type",
      "start",
      "end",
      "start_at",
      "end_at"
    ],
    "type": "object"
  },
  {
    "properties": {
      "center": {
        "type": "string"
      },
      "center_at": {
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
      "radius": {
        "format": "double",
        "type": "number"
      },
      "type": {
        "const": "circle",
        "type": "string"
      }
    },
    "required": [
      "type",
      "center",
      "center_at",
      "radius"
    ],
    "type": "object"
  },
  {
    "properties": {
      "center": {
        "type": "string"
      },
      "center_at": {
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
      "end": {
        "type": "string"
      },
      "end_at": {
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
      "radius": {
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "start": {
        "type": "string"
      },
      "start_at": {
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
      "type": {
        "const": "arc",
        "type": "string"
      }
    },
    "required": [
      "type",
      "center",
      "start",
      "end",
      "center_at",
      "start_at",
      "end_at",
      "radius"
    ],
    "type": "object"
  },
  {
    "properties": {
      "center": {
        "type": "string"
      },
      "center_at": {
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
      "major": {
        "description": "The end of the major axis.",
        "type": "string"
      },
      "major_at": {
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
      "minor_radius": {
        "format": "double",
        "type": "number"
      },
      "type": {
        "const": "ellipse",
        "type": "string"
      }
    },
    "required": [
      "type",
      "center",
      "major",
      "center_at",
      "major_at",
      "minor_radius"
    ],
    "type": "object"
  },
  {
    "properties": {
      "control": {
        "description": "Whether `points` are control points of a B-spline, not fit points.",
        "type": "boolean"
      },
      "degree": {
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "knots": {
        "description": "A control spline with its own knots (a projected free-form edge).",
        "items": {
          "format": "double",
          "type": "number"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "periodic": {
        "type": "boolean"
      },
      "points": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "points_at": {
        "items": {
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
        "type": "array"
      },
      "tangent_handles": {
        "description": "A fit spline's tangent handles: the end of each handle and the construction line to it.",
        "items": {
          "$ref": "#/$defs/SplineTangentHandle"
        },
        "type": "array"
      },
      "type": {
        "const": "spline",
        "type": "string"
      },
      "weights": {
        "description": "Its weights, when it has any.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "type": [
          "array",
          "null"
        ]
      }
    },
    "required": [
      "type",
      "points",
      "points_at",
      "control",
      "degree",
      "periodic",
      "tangent_handles"
    ],
    "type": "object"
  },
  {
    "properties": {
      "apex": {
        "type": "string"
      },
      "apex_at": {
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
      "end": {
        "type": "string"
      },
      "end_at": {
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
      "rho": {
        "format": "double",
        "type": "number"
      },
      "start": {
        "type": "string"
      },
      "start_at": {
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
      "type": {
        "const": "conic",
        "type": "string"
      }
    },
    "required": [
      "type",
      "start",
      "end",
      "apex",
      "start_at",
      "end_at",
      "apex_at",
      "rho"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "properties": {
      "end": {
        "type": "string"
      },
      "end_at": {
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
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "start": {
        "type": "string"
      },
      "start_at": {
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
      "type": {
        "const": "line",
        "type": "string"
      }
    },
    "required": [
      "type",
      "start",
      "end",
      "start_at",
      "end_at"
    ],
    "type": "object"
  },
  {
    "properties": {
      "center": {
        "type": "string"
      },
      "center_at": {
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
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "radius": {
        "format": "double",
        "type": "number"
      },
      "type": {
        "const": "circle",
        "type": "string"
      }
    },
    "required": [
      "type",
      "center",
      "center_at",
      "radius"
    ],
    "type": "object"
  },
  {
    "properties": {
      "center": {
        "type": "string"
      },
      "center_at": {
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
      "end": {
        "type": "string"
      },
      "end_at": {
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
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "radius": {
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "start": {
        "type": "string"
      },
      "start_at": {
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
      "type": {
        "const": "arc",
        "type": "string"
      }
    },
    "required": [
      "type",
      "center",
      "start",
      "end",
      "center_at",
      "start_at",
      "end_at",
      "radius"
    ],
    "type": "object"
  },
  {
    "properties": {
      "center": {
        "type": "string"
      },
      "center_at": {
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
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "major": {
        "description": "The end of the major axis.",
        "type": "string"
      },
      "major_at": {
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
      "minor_radius": {
        "format": "double",
        "type": "number"
      },
      "type": {
        "const": "ellipse",
        "type": "string"
      }
    },
    "required": [
      "type",
      "center",
      "major",
      "center_at",
      "major_at",
      "minor_radius"
    ],
    "type": "object"
  },
  {
    "properties": {
      "control": {
        "description": "Whether `points` are control points of a B-spline, not fit points.",
        "type": "boolean"
      },
      "degree": {
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "knots": {
        "description": "A control spline with its own knots (a projected free-form edge).",
        "items": {
          "format": "double",
          "type": "number"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "periodic": {
        "type": "boolean"
      },
      "points": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "points_at": {
        "items": {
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
        "type": "array"
      },
      "tangent_handles": {
        "description": "A fit spline's tangent handles: the end of each handle and the construction line to it.",
        "items": {
          "$ref": "#/$defs/SplineTangentHandle"
        },
        "type": "array"
      },
      "type": {
        "const": "spline",
        "type": "string"
      },
      "weights": {
        "description": "Its weights, when it has any.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "type": [
          "array",
          "null"
        ]
      }
    },
    "required": [
      "type",
      "points",
      "points_at",
      "control",
      "degree",
      "periodic",
      "tangent_handles"
    ],
    "type": "object"
  },
  {
    "properties": {
      "apex": {
        "type": "string"
      },
      "apex_at": {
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
      "end": {
        "type": "string"
      },
      "end_at": {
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
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "rho": {
        "format": "double",
        "type": "number"
      },
      "start": {
        "type": "string"
      },
      "start_at": {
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
      "type": {
        "const": "conic",
        "type": "string"
      }
    },
    "required": [
      "type",
      "start",
      "end",
      "apex",
      "start_at",
      "end_at",
      "apex_at",
      "rho"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
