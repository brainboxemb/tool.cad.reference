{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "assembly.intended_contact.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-assembly.intended_contact.add.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.intended_contact.add.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
    "description": "Save a pair of parts as touching or overlapping by design, with why: Interference and\nClearance then list the pair as intended, apart from the clashes to fix. A pair saved again\ntakes the new reason. One undo step.",
    "properties": {
      "a": {
        "$ref": "#/$defs/PartRef",
        "description": "One side: a body's name, or an occurrence's id or name, which means every body under it."
      },
      "b": {
        "$ref": "#/$defs/PartRef",
        "description": "The other side, in the same forms."
      },
      "reason": {
        "description": "Why the two are meant to meet, such as \"soldered to its pad\". Not blank.",
        "maxLength": 500,
        "minLength": 1,
        "type": "string"
      }
    },
    "required": [
      "a",
      "b",
      "reason"
    ],
    "title": "IntendedContactAddParams",
    "type": "object"
  },
  "output": {
    "$defs": {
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
      "IntendedContactInfo": {
        "description": "A saved pair.",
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
            "description": "Why the two are meant to meet.",
            "type": "string"
          }
        },
        "required": [
          "a",
          "b",
          "reason"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `assembly.intended_contact.add` returns.",
    "properties": {
      "contact": {
        "$ref": "#/$defs/IntendedContactInfo",
        "description": "The pair as saved."
      },
      "count": {
        "description": "How many pairs the design saves now.",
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
      "replaced": {
        "description": "Whether the pair was saved already and took the new reason.",
        "type": "boolean"
      }
    },
    "required": [
      "contact",
      "replaced",
      "count"
    ],
    "title": "IntendedContactSaved",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
