{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.note.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-drawing.note.add.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.note.add.md)

[Current command](../commands/drawing.note.add.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/align ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/align `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "Which end of its text sits at its place: `left` (the default: the note starts where it is placed), `centre` or `right`.\nEach line of a note with several stands the same way: starting at the place for `left`, centred on it for `centre`, ending at it for `right`.",
  "enum": [
    "left",
    "centre",
    "center",
    "right"
  ],
  "type": "string"
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/BranchResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/CandidateResult/oneOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/FieldResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/align ` | See value pair 4 | See value pair 4 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/record/description ` | ` "The record, as the drawing saves it." ` | `` "The record, as the drawing saves it. It has no `align` for a note saved before alignments." `` |
| ` /properties/warnings/description ` | ` "What to know about it: a view edited since to leave out what its leader points at." ` | ` "What to know about it: a view edited since to leave out what its leader points at, or its\ntext running off the paper." ` |

#### Value pair 2: ` /$defs/CandidateResult/oneOf `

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

#### Value pair 4: ` /properties/align `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "Which end of its text sits at its place; absent for a note saved before alignments, whose block is centred\non it with its lines starting at the block's left edge.",
  "enum": [
    "left",
    "centre",
    "center",
    "right"
  ],
  "type": "string"
}
```

Native metadata comparison only; runtime compatibility is not verified.
