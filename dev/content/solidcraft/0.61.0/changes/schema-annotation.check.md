{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-annotation.check.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.check.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `annotation.check` takes.",
    "properties": {
      "component": {
        "default": null,
        "description": "Only this component's annotations (default: every component's).",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "title": "CheckParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "CheckCount": {
        "description": "How many findings of one kind.",
        "properties": {
          "count": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "kind": {
            "$ref": "#/$defs/CheckKind"
          }
        },
        "required": [
          "kind",
          "count"
        ],
        "type": "object"
      },
      "CheckFinding": {
        "description": "One thing `annotation.check` found.",
        "properties": {
          "component": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "fix": {
            "description": "What fixes it, with the command that does it.",
            "type": "string"
          },
          "kind": {
            "$ref": "#/$defs/CheckKind"
          },
          "object": {
            "$ref": "#/$defs/CheckedRecord"
          },
          "plane": {
            "description": "The plane it is on (none for a bend note on no plane).",
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "why": {
            "description": "What is wrong.",
            "type": "string"
          }
        },
        "required": [
          "kind",
          "object",
          "component",
          "why",
          "fix"
        ],
        "type": "object"
      },
      "CheckKind": {
        "description": "What a finding of `annotation.check` is about.",
        "oneOf": [
          {
            "const": "lost",
            "description": "What it references is gone from the model.",
            "type": "string"
          },
          {
            "const": "ambiguous",
            "description": "Its name finds several faces or edges, and none is chosen.",
            "type": "string"
          },
          {
            "const": "suppressed",
            "description": "A feature it depends on is suppressed or rolled back.",
            "type": "string"
          },
          {
            "const": "failed",
            "description": "A feature it depends on failed.",
            "type": "string"
          },
          {
            "const": "unmeasurable",
            "description": "It can't be worked out yet (for example on a placed component).",
            "type": "string"
          },
          {
            "const": "missing_datum",
            "description": "A frame names a datum letter no datum feature of its component has.",
            "type": "string"
          },
          {
            "const": "invalid_frame",
            "description": "A frame whose grammar its component's standard or its pick refuses.",
            "type": "string"
          },
          {
            "const": "duplicate_datum",
            "description": "A datum feature whose letters another of its component has too.",
            "type": "string"
          },
          {
            "const": "other_component",
            "description": "A frame or datum feature on a face or edge of a body of another component.",
            "type": "string"
          },
          {
            "const": "not_a_size",
            "description": "A frame or datum feature on a plane dimension that measures no feature of size: a\nlocation, a pitch, a length along an arc, or two faces that face the same way.",
            "type": "string"
          }
        ]
      },
      "CheckedRecord": {
        "description": "The record a finding names.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "description": "Its id; a dimension's constraint id."
          },
          "kind": {
            "description": "`plane`, `frame`, `datum`, `dimension` or `bend_note`.",
            "type": "string"
          }
        },
        "required": [
          "kind",
          "id"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `annotation.check` returns.",
    "properties": {
      "counts": {
        "items": {
          "$ref": "#/$defs/CheckCount"
        },
        "type": "array"
      },
      "findings": {
        "items": {
          "$ref": "#/$defs/CheckFinding"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "findings",
      "counts"
    ],
    "title": "CheckResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
