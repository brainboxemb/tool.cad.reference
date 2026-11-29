{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.note.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.note.edit.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.note.edit.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "BranchParam": {
        "description": "Another leader of a note on a view, picked as its anchor's edge or corner is.",
        "oneOf": [
          {
            "additionalProperties": false,
            "description": "Its leader ends on the edge's middle.",
            "properties": {
              "edge": {
                "$ref": "#/$defs/DrawingDimensionEdge"
              }
            },
            "required": [
              "edge"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "Its leader ends on the corner or the centre.",
            "properties": {
              "corner": {
                "$ref": "#/$defs/DrawingDimensionCorner"
              }
            },
            "required": [
              "corner"
            ],
            "type": "object"
          }
        ]
      },
      "BranchesSet": {
        "additionalProperties": false,
        "description": "The branches an edit takes out and adds, as a dimension set's targets edit does.",
        "properties": {
          "add": {
            "description": "Branches added after those that stay.",
            "items": {
              "$ref": "#/$defs/BranchParam"
            },
            "type": "array"
          },
          "remove": {
            "default": [],
            "description": "Branches taken out, by their numbers from 0 as the list is now; each once.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          }
        },
        "type": "object"
      },
      "DrawingDimensionCorner": {
        "anyOf": [
          {
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "type": "object"
          }
        ],
        "description": "A corner: a point [x, y, z] in the design's frame, or {point} or {edges: [2 to 16 edges that meet there]}, or {centre: an edge that is a circle or an arc} for its centre (a hole's), with path? as an edge's."
      },
      "DrawingDimensionEdge": {
        "anyOf": [
          {
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "type": "object"
          }
        ],
        "description": "An edge: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top."
      },
      "DrawingNoteId": {
        "description": "A note's id: 13 characters of lowercase Crockford base32.",
        "type": "string"
      },
      "NoteContent": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "type": "array"
          }
        ],
        "description": "What a note says: plain text, or a list of {text} and {field: {source: component|drawing|sheet|revision, key, format?}}."
      },
      "NoteSet": {
        "additionalProperties": false,
        "description": "What `drawing.note.edit` changes, each only when given. What a note belongs to isn't one of them:\nto point at something else, add a new one.",
        "properties": {
          "at": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "branches": {
            "$ref": "#/$defs/BranchesSet"
          },
          "cap_mm": {
            "description": "Its text height, or `null` for the drawing's.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "content": {
            "$ref": "#/$defs/NoteContent"
          }
        },
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.note.edit` takes: the note, and what to change.",
    "properties": {
      "note": {
        "$ref": "#/$defs/DrawingNoteId"
      },
      "set": {
        "$ref": "#/$defs/NoteSet"
      }
    },
    "required": [
      "note",
      "set"
    ],
    "title": "EditParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.note.edit` returns.",
    "properties": {
      "changed": {
        "description": "The fields the edit changed.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "note": {
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "note",
      "changed"
    ],
    "title": "EditResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
