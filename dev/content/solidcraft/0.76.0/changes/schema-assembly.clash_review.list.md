{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "assembly.clash_review.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-assembly.clash_review.list.html"
}

**Added** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.clash_review.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "No parameters: `assembly.clash_review.list` lists every decision.",
    "title": "ClashReviewListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ClashDecisionInfo": {
        "description": "A saved decision.",
        "properties": {
          "a": {
            "$ref": "#/$defs/ContactSideInfo"
          },
          "b": {
            "$ref": "#/$defs/ContactSideInfo"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "reason": {
            "type": [
              "string",
              "null"
            ]
          },
          "state": {
            "$ref": "#/$defs/ClashDecisionState"
          }
        },
        "required": [
          "a",
          "b",
          "state"
        ],
        "type": "object"
      },
      "ClashDecisionState": {
        "description": "What a person decided about a pair.",
        "oneOf": [
          {
            "const": "accepted",
            "description": "They are meant to meet. The same as an intended contact (`assembly.intended_contact.add`).",
            "type": "string"
          },
          {
            "const": "to_fix",
            "description": "A clash to be fixed.",
            "type": "string"
          },
          {
            "const": "open",
            "description": "Not settled yet.",
            "type": "string"
          }
        ]
      },
      "ContactSideInfo": {
        "description": "One side of a saved pair.",
        "properties": {
          "body": {
            "description": "The body, by its name in the design, when the side is a body.",
            "type": [
              "string",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "found": {
            "description": "Whether the design still has it. A pair with a side it no longer has matches nothing.",
            "type": "boolean"
          },
          "name": {
            "description": "The body's or the occurrence's name as the design shows it now.",
            "type": "string"
          },
          "occurrence": {
            "description": "The occurrence's id, when the side is an occurrence (every body under it).",
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          }
        },
        "required": [
          "name",
          "found"
        ],
        "type": "object"
      },
      "SavedCheck": {
        "description": "The saved check: its settings, as `inspect.clearance` takes them, and how much it found.",
        "properties": {
          "clearance": {
            "format": "double",
            "type": "number"
          },
          "configuration": {
            "description": "The configuration that was active. Absent for none.",
            "type": [
              "string",
              "null"
            ]
          },
          "envelopes": {
            "type": "boolean"
          },
          "findings": {
            "description": "How many findings are saved to compare with.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "ignore_thread_engagement": {
            "type": "boolean"
          },
          "min_volume": {
            "format": "double",
            "type": "number"
          },
          "skip_within": {
            "type": [
              "string",
              "null"
            ]
          },
          "tolerance": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "clearance",
          "min_volume",
          "tolerance",
          "findings"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `assembly.clash_review.list` returns.",
    "properties": {
      "check": {
        "anyOf": [
          {
            "$ref": "#/$defs/SavedCheck"
          },
          {
            "type": "null"
          }
        ],
        "description": "The last saved check. Absent when there is none."
      },
      "decisions": {
        "description": "Every decision: the intended contacts as accepted ones, then those to fix and open, each in\nthe order saved.",
        "items": {
          "$ref": "#/$defs/ClashDecisionInfo"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "decisions"
    ],
    "title": "ClashReviewList",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
