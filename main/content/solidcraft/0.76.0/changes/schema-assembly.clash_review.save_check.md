{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "assembly.clash_review.save_check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-assembly.clash_review.save_check.html"
}

**Added** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.clash_review.save_check.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Check the whole design and save what it finds as the check to compare later ones with. A\ndecided pair keeps the values it was decided on, so a changed one stays changed until it is\ndecided again; a finding that could not be checked is kept as it was. One undo step.",
    "properties": {
      "clearance": {
        "default": null,
        "description": "Pairs closer than this are findings, in mm: 0 to 1 000 000. As every setting here, it is\nthe last saved check's when left out, else the default of `inspect.clearance` (0).",
        "exclusiveMaximum": 1000000000.0,
        "maximum": 1000000.0,
        "minimum": 0,
        "type": [
          "number",
          "null"
        ]
      },
      "envelopes": {
        "default": null,
        "description": "True checks each component envelope instead of the bodies inside it (false).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "ignore_thread_engagement": {
        "default": null,
        "description": "True leaves out a threaded part in a tapped hole of its own thread (false).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "min_volume": {
        "default": null,
        "description": "Smaller overlaps count as contact, in mm³ (0.01).",
        "exclusiveMaximum": 1000000000.0,
        "maximum": 1000000000.0,
        "minimum": 0,
        "type": [
          "number",
          "null"
        ]
      },
      "skip_within": {
        "description": "Pairs not to check: of bodies of one occurrence (`occurrence`), or inside one placed component, its subcomponents included (`component`). null checks every pair.",
        "enum": [
          "occurrence",
          "component",
          null
        ]
      },
      "tolerance": {
        "default": null,
        "description": "A gap below this is contact, in mm: 0 to 1 (1e-6).",
        "exclusiveMaximum": 1000000000.0,
        "maximum": 1.0,
        "minimum": 0,
        "type": [
          "number",
          "null"
        ]
      }
    },
    "title": "ClashReviewSaveCheckParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ReviewCounts": {
        "description": "How many pairs are in each state.",
        "properties": {
          "accepted": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "changed": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "fixed": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "new": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "not_checked": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "open": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "to_fix": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "new",
          "changed",
          "open",
          "to_fix",
          "accepted",
          "fixed",
          "not_checked"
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
    "description": "What `assembly.clash_review.save_check` returns.",
    "properties": {
      "check": {
        "$ref": "#/$defs/SavedCheck",
        "description": "The check as saved."
      },
      "counts": {
        "$ref": "#/$defs/ReviewCounts",
        "description": "How the design compared with the check saved before."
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
      "check",
      "counts"
    ],
    "title": "ClashReviewSaved",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
