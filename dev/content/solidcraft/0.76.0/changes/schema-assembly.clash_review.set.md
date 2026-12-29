{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "assembly.clash_review.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-assembly.clash_review.set.html"
}

**Added** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.clash_review.set.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
      "PartRef": {
        "description": "An occurrence's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Save what was decided about a pair of parts that clash or come too close: accepted (they are\nmeant to meet), to fix, or open (not settled). The overlap or gap the pair has now is saved with\nit, so a later check says when it is another one. A pair decided again takes the new decision\nand the new values. One undo step.",
    "properties": {
      "a": {
        "$ref": "#/$defs/PartRef",
        "description": "One side: a body's name, or an occurrence's id or name, which means every body under it."
      },
      "b": {
        "$ref": "#/$defs/PartRef",
        "description": "The other side, in the same forms."
      },
      "clearance": {
        "default": null,
        "description": "Gaps below this are saved with the decision, in mm: 0 to 1 000 000 (default: the last saved\ncheck's, else 0).",
        "exclusiveMaximum": 1000000000.0,
        "maximum": 1000000.0,
        "minimum": 0,
        "type": [
          "number",
          "null"
        ]
      },
      "reason": {
        "default": null,
        "description": "Why, such as \"press fit\". Needed to accept a pair; left out, a pair decided the same way\nbefore keeps its reason.",
        "maxLength": 500,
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
    "title": "ClashReviewSetParams",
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `assembly.clash_review.set` returns.",
    "properties": {
      "count": {
        "description": "How many decisions the design saves now, the intended contacts among them.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "decision": {
        "$ref": "#/$defs/ClashDecisionInfo",
        "description": "The decision as saved."
      },
      "findings": {
        "description": "How many overlaps and gaps the two sides have now.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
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
      },
      "removed": {
        "description": "Whether the decision was taken out: a pair whose part is gone, set to open.",
        "type": "boolean"
      },
      "replaced": {
        "description": "Whether the pair had a decision before.",
        "type": "boolean"
      }
    },
    "required": [
      "decision",
      "replaced",
      "findings",
      "count"
    ],
    "title": "ClashReviewSet",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
