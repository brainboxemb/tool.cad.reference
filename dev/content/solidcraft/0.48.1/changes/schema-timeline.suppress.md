{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "timeline.suppress — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-timeline.suppress.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/timeline.suppress.md)

[Current command](../commands/timeline.suppress.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 1: ` /anyOf `

**0.45.0**

```json
[
  {
    "description": "One feature, given as `feature`.",
    "properties": {
      "feature": {
        "description": "The feature, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "suppressed": {
        "description": "Whether it is suppressed now.",
        "type": "boolean"
      }
    },
    "required": [
      "feature",
      "suppressed"
    ],
    "type": "object"
  },
  {
    "description": "Features: `features` was given (not `null`), or more than one feature came out of the\ncall, and no folders were given.",
    "properties": {
      "features": {
        "description": "The features changed, by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "suppressed": {
        "description": "Whether they are suppressed now.",
        "type": "boolean"
      }
    },
    "required": [
      "features",
      "suppressed"
    ],
    "type": "object"
  },
  {
    "description": "Timeline folders were given.",
    "properties": {
      "features": {
        "description": "The features changed, by id: those given and those of the folders.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "groups": {
        "description": "The folders given, by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "joints": {
        "description": "The joints changed, by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "suppressed": {
        "description": "Whether they are suppressed now.",
        "type": "boolean"
      }
    },
    "required": [
      "features",
      "joints",
      "groups",
      "suppressed"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "One feature, given as `feature`.",
    "properties": {
      "feature": {
        "description": "The feature, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "suppressed": {
        "description": "Whether it is suppressed now.",
        "type": "boolean"
      }
    },
    "required": [
      "feature",
      "suppressed"
    ],
    "type": "object"
  },
  {
    "description": "Features: `features` was given (not `null`), or more than one feature came out of the\ncall, and no folders were given.",
    "properties": {
      "features": {
        "description": "The features changed, by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "suppressed": {
        "description": "Whether they are suppressed now.",
        "type": "boolean"
      }
    },
    "required": [
      "features",
      "suppressed"
    ],
    "type": "object"
  },
  {
    "description": "Timeline folders were given.",
    "properties": {
      "features": {
        "description": "The features changed, by id: those given and those of the folders.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "groups": {
        "description": "The folders given, by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "joints": {
        "description": "The joints changed, by id.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "suppressed": {
        "description": "Whether they are suppressed now.",
        "type": "boolean"
      }
    },
    "required": [
      "features",
      "joints",
      "groups",
      "suppressed"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
