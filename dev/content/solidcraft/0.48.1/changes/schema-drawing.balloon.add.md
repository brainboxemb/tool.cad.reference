{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.balloon.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-drawing.balloon.add.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.balloon.add.md)

[Current command](../commands/drawing.balloon.add.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/edge/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/edge/description `

**0.45.0**

```json
"The edge its arrow points at, with `path`: the occurrences its body is placed through, from\nthe top, which is the part the balloon numbers."
```

**0.48.1**

```json
"The edge its arrow points at. `path` is a field of this object, not of the call: the ids of\nthe occurrences its body is placed through, from the top (at least one), which is the part\nthe balloon numbers. Example: `{\"point\": [40, 0, 0], \"path\": [3]}`. A design of one part,\nwith no component, has no occurrence to name: place the part as a component first."
```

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
