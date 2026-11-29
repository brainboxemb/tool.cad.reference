{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.trim.path — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.trim.path.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.trim.path.md)

[Current command](../commands/sketch.trim.path.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/Created/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/TrimOutcome/anyOf ` | See value pair 2 | See value pair 2 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 2: ` /$defs/TrimOutcome/anyOf `

**0.45.0**

```json
[
  {
    "description": "Nothing crossed the curve: it went whole.",
    "properties": {
      "deleted": {
        "description": "The curve that went.",
        "type": "string"
      },
      "offset_released": {
        "description": "Single-line offsets whose linked extents the trim released.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "deleted"
    ],
    "type": "object"
  },
  {
    "description": "A free-form curve (a spline) was trimmed: it was replaced by pieces.",
    "properties": {
      "offset_released": {
        "description": "Single-line offsets whose linked extents the trim released.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "pieces": {
        "description": "The ids of the pieces that are left; `null` when nothing was left to cut at.",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "trimmed": {
        "description": "The curve that was trimmed.",
        "type": "string"
      }
    },
    "required": [
      "trimmed",
      "pieces"
    ],
    "type": "object"
  },
  {
    "description": "The piece went; the curve keeps its id and the rest is joined to what cut it.",
    "properties": {
      "offset_released": {
        "description": "Single-line offsets whose linked extents the trim released.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "trimmed": {
        "description": "The curve that was trimmed.",
        "type": "string"
      }
    },
    "required": [
      "trimmed"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "Nothing crossed the curve: it went whole.",
    "properties": {
      "deleted": {
        "description": "The curve that went.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "offset_released": {
        "description": "Single-line offsets whose linked extents the trim released.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "deleted"
    ],
    "type": "object"
  },
  {
    "description": "A free-form curve (a spline) was trimmed: it was replaced by pieces.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "offset_released": {
        "description": "Single-line offsets whose linked extents the trim released.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "pieces": {
        "description": "The ids of the pieces that are left; `null` when nothing was left to cut at.",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "trimmed": {
        "description": "The curve that was trimmed.",
        "type": "string"
      }
    },
    "required": [
      "trimmed",
      "pieces"
    ],
    "type": "object"
  },
  {
    "description": "The piece went; the curve keeps its id and the rest is joined to what cut it.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "offset_released": {
        "description": "Single-line offsets whose linked extents the trim released.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "trimmed": {
        "description": "The curve that was trimmed.",
        "type": "string"
      }
    },
    "required": [
      "trimmed"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
