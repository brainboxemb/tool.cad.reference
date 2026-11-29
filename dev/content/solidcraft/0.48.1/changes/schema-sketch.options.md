{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.options — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.options.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.options.md)

[Current command](../commands/sketch.options.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/SketchOptions/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SketchSolve/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /anyOf ` | See value pair 3 | See value pair 3 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 3: ` /anyOf `

**0.45.0**

```json
[
  {
    "description": "No option was given: only read.",
    "properties": {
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

**0.48.1**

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

Native metadata comparison only; runtime compatibility is not verified.
