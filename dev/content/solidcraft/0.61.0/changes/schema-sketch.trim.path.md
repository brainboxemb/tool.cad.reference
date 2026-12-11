{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.trim.path — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.trim.path.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.trim.path.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/TrimOutcome/anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/TrimOutcome/anyOf `

**0.57.0**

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

**0.61.0**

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
      "follows": {
        "description": "The projected curve the kept piece follows when the model changes: the trim cut a live\ncopy of it and the curve itself stays, hidden, in its link.",
        "type": [
          "string",
          "null"
        ]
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
