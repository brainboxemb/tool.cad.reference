{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.balloon.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-drawing.balloon.inspect.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.balloon.inspect.md)

[Current command](../commands/drawing.balloon.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/CandidateResult/oneOf ` | See value pair 1 | See value pair 1 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 1: ` /$defs/CandidateResult/oneOf `

**0.45.0**

```json
[
  {
    "additionalProperties": false,
    "description": "An edge, as `{body, index}` names it.",
    "properties": {
      "edge": {
        "properties": {
          "body": {
            "type": "string"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "body",
          "index"
        ],
        "type": "object"
      }
    },
    "required": [
      "edge"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A point where the named edges meet, in the design's frame.",
    "properties": {
      "corner": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      }
    },
    "required": [
      "corner"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A face, as `{body, index}` names it.",
    "properties": {
      "face": {
        "properties": {
          "body": {
            "type": "string"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "body",
          "index"
        ],
        "type": "object"
      }
    },
    "required": [
      "face"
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
    "description": "An edge, as `{body, index}` names it.",
    "properties": {
      "edge": {
        "properties": {
          "body": {
            "type": "string"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "body",
          "index"
        ],
        "type": "object"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "edge"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A point where the named edges meet, in the design's frame.",
    "properties": {
      "corner": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "corner"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A face, as `{body, index}` names it.",
    "properties": {
      "face": {
        "properties": {
          "body": {
            "type": "string"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "body",
          "index"
        ],
        "type": "object"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "face"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
