{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.loose_ends — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.loose_ends.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.loose_ends.md)

[Current command](../commands/sketch.loose_ends.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/OpenEnd/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Touches/oneOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/UntiedEnd/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 2: ` /$defs/Touches/oneOf `

**0.45.0**

```json
[
  {
    "additionalProperties": false,
    "description": "Another curve's end, by point id.",
    "properties": {
      "point": {
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "point"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A curve, by id.",
    "properties": {
      "curve": {
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "curve"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "additionalProperties": false,
    "description": "Another curve's end, by point id.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "point": {
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "point"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A curve, by id.",
    "properties": {
      "curve": {
        "type": [
          "string",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "curve"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
