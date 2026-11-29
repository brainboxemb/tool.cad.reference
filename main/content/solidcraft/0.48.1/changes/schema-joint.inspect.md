{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "joint.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-joint.inspect.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/joint.inspect.md)

[Current command](../commands/joint.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/CamLift/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Coupling/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/EdgeReference/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/FaceReference/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/InspectedJoint/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/JointExpressions/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/JointExpressions/properties/limits ` | See value pair 7 | See value pair 7 |
| ` /$defs/JointExpressions/properties/offset_x ` | **Not present** | ` {"description": "The lateral x offset's expression.", "type": ["string", "null"]} ` |
| ` /$defs/JointExpressions/properties/offset_y ` | **Not present** | ` {"description": "The lateral y offset's expression.", "type": ["string", "null"]} ` |
| ` /$defs/JointLink/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/JointSide/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/MadeBy/anyOf ` | See value pair 12 | See value pair 12 |
| ` /$defs/NamedValue/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Omitted/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Reference/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Snap/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SweptFrom/anyOf ` | See value pair 17 | See value pair 17 |
| ` /$defs/WorldFrame/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 7: ` /$defs/JointExpressions/properties/limits `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "The expressions of each value's limits by index, as `[minimum, maximum]`, `null` for an\nend that is a number.",
  "items": {
    "items": {
      "type": [
        "string",
        "null"
      ]
    },
    "maxItems": 2,
    "minItems": 2,
    "type": "array"
  },
  "type": "array"
}
```

#### Value pair 12: ` /$defs/MadeBy/anyOf `

**0.45.0**

```json
[
  {
    "description": "The feature.",
    "properties": {
      "id": {
        "description": "Its id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "name": {
        "description": "Its name.",
        "type": "string"
      },
      "type": {
        "description": "Its type.",
        "type": "string"
      }
    },
    "required": [
      "id",
      "name",
      "type"
    ],
    "type": "object"
  },
  {
    "description": "The feature is gone.",
    "properties": {
      "error": {
        "description": "Why there is none.",
        "type": "string"
      },
      "id": {
        "description": "The id the name refers to.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "id",
      "error"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "The feature.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "id": {
        "description": "Its id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "name": {
        "description": "Its name.",
        "type": "string"
      },
      "type": {
        "description": "Its type.",
        "type": "string"
      }
    },
    "required": [
      "id",
      "name",
      "type"
    ],
    "type": "object"
  },
  {
    "description": "The feature is gone.",
    "properties": {
      "error": {
        "description": "Why there is none.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "id": {
        "description": "The id the name refers to.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "id",
      "error"
    ],
    "type": "object"
  }
]
```

#### Value pair 17: ` /$defs/SweptFrom/anyOf `

**0.45.0**

```json
[
  {
    "description": "The curve, in a sketch the feature takes.",
    "properties": {
      "curve": {
        "description": "The curve's id in the sketch.",
        "type": "string"
      },
      "curve_type": {
        "description": "The curve's type (line, arc, circle, …).",
        "type": [
          "string",
          "null"
        ]
      },
      "id": {
        "description": "The sketch feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "name": {
        "description": "Its name.",
        "type": "string"
      }
    },
    "required": [
      "id",
      "name",
      "curve",
      "curve_type"
    ],
    "type": "object"
  },
  {
    "description": "No sketch of the feature has the curve.",
    "properties": {
      "curve": {
        "description": "The curve's id.",
        "type": "string"
      },
      "error": {
        "description": "Why there is no such curve.",
        "type": "string"
      }
    },
    "required": [
      "curve",
      "error"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "The curve, in a sketch the feature takes.",
    "properties": {
      "curve": {
        "description": "The curve's id in the sketch.",
        "type": "string"
      },
      "curve_type": {
        "description": "The curve's type (line, arc, circle, …).",
        "type": [
          "string",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "id": {
        "description": "The sketch feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "name": {
        "description": "Its name.",
        "type": "string"
      }
    },
    "required": [
      "id",
      "name",
      "curve",
      "curve_type"
    ],
    "type": "object"
  },
  {
    "description": "No sketch of the feature has the curve.",
    "properties": {
      "curve": {
        "description": "The curve's id.",
        "type": "string"
      },
      "error": {
        "description": "Why there is no such curve.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "curve",
      "error"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
