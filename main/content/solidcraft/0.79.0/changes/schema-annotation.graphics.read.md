{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.graphics.read — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-annotation.graphics.read.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.graphics.read.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "feature": {
        "description": "Import feature returned by file.insert_step. STEP ids are local to that file.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "items": {
        "description": "Top-level callouts or standalone occurrences. Omit for all in this file.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "search": {
        "description": "Substring of the original text, name or kind hint. Ignores case.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "feature"
    ],
    "title": "ReviewParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Reading": {
        "properties": {
          "faces": {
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
          "item": {
            "description": "STEP record numbers, never ids of authored annotations or of model faces.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "kinds": {
            "description": "Names on the drawn items. Hints only.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "missing": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "name": {
            "type": "string"
          },
          "occurrences": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "planes": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "reasons": {
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "semantic": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "state": {
            "$ref": "#/$defs/ReviewState"
          },
          "texts": {
            "items": {
              "$ref": "#/$defs/SourceText"
            },
            "type": "array"
          }
        },
        "required": [
          "item",
          "name",
          "occurrences",
          "kinds",
          "texts",
          "planes",
          "faces",
          "semantic",
          "missing",
          "state",
          "reasons"
        ],
        "type": "object"
      },
      "ReviewState": {
        "oneOf": [
          {
            "const": "linked",
            "description": "Linked to existing data, even if SolidCraft did not import the requirement.",
            "type": "string"
          },
          {
            "const": "unknown",
            "description": "Missing or ambiguous evidence.",
            "type": "string"
          },
          {
            "const": "check",
            "description": "Check the text, target and units before entering any values.",
            "type": "string"
          }
        ]
      },
      "SourceText": {
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "owner": {
            "description": "The callout or occurrence that owns this text.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "placement": {
            "description": "Literal placement in the STEP file, when supplied.",
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "record": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "source": {
            "description": "literal or validation",
            "type": "string"
          },
          "text": {
            "description": "Decoded STEP string, including the original separators and signs.",
            "type": "string"
          }
        },
        "required": [
          "owner",
          "record",
          "placement",
          "source",
          "text"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "feature": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "readings": {
        "items": {
          "$ref": "#/$defs/Reading"
        },
        "type": "array"
      }
    },
    "required": [
      "feature",
      "readings"
    ],
    "title": "ReviewResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
