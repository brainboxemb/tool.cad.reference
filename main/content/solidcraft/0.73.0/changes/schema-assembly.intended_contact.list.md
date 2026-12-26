{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "assembly.intended_contact.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-assembly.intended_contact.list.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.intended_contact.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "No parameters: `assembly.intended_contact.list` lists every saved pair.",
    "title": "IntendedContactListParams",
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
    "description": "What `assembly.intended_contact.list` returns.",
    "properties": {
      "contacts": {
        "description": "Every saved pair, in the order saved.",
        "items": {
          "$ref": "#/$defs/IntendedContactInfo"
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
      "contacts"
    ],
    "title": "IntendedContacts",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
