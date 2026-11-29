{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "occurrence.bom_type — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-occurrence.bom_type.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/occurrence.bom_type.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      },
      "OccurrencePath": {
        "description": "Occurrence ids from the design down to the placement.",
        "items": {
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 64,
        "minItems": 1,
        "type": "array"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Let one occurrence count as another bill of materials type in every bill of materials, in\nplace of its component's, or as its component again. An occurrence inside a subassembly\nbelongs to its definition, so the type holds wherever the subassembly is placed. One undo step.",
    "properties": {
      "bom_type": {
        "anyOf": [
          {
            "enum": [
              "normal",
              "phantom",
              "reference",
              "purchased",
              "inseparable",
              "same_as_component"
            ],
            "type": "string"
          },
          {
            "type": "null"
          }
        ],
        "description": "The type it counts as, or `same_as_component` (or null) for its component's."
      },
      "occurrence": {
        "$ref": "#/$defs/IdOrName",
        "description": "The occurrence: its id, or its name."
      },
      "path": {
        "$ref": "#/$defs/OccurrencePath",
        "description": "Its placement, checked when given: the occurrence ids from the design down to it."
      }
    },
    "required": [
      "occurrence",
      "bom_type"
    ],
    "title": "OccurrenceBomTypeParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `occurrence.bom_type` returns.",
    "properties": {
      "bom_type": {
        "description": "Its own type now, or `same_as_component`.",
        "type": "string"
      },
      "changed": {
        "description": "Whether this call changed it (an undo step).",
        "type": "boolean"
      },
      "effective": {
        "description": "The type it counts as: its own, else its component's.",
        "type": "string"
      },
      "occurrence": {
        "description": "The occurrence's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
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
      "occurrence",
      "bom_type",
      "effective",
      "changed"
    ],
    "title": "OccurrenceBomTypeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
