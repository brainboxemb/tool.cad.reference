{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "material.contact — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-material.contact.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/material.contact.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set how a material, built-in or this design's, touches others in a simulation: its friction\nand restitution, or clear them. The OpenUSD physics export writes them as a physics material on\nthe colliders of the bodies made of it. One undo step.",
    "properties": {
      "clear": {
        "default": null,
        "description": "True clears the material's contact properties. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "dynamic_friction": {
        "default": null,
        "description": "The friction coefficient while sliding, 0 to 100.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "material": {
        "description": "The material, built-in or this design's.",
        "type": "string"
      },
      "restitution": {
        "default": null,
        "description": "The share of the approach speed a bounce keeps, 0 to 1. Default: 0.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "static_friction": {
        "default": null,
        "description": "The friction coefficient before sliding starts, 0 to 100.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "material"
    ],
    "title": "MaterialContactParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "MaterialContact": {
        "description": "A material's contact properties as `material.contact` and `material.inspect` return them.",
        "properties": {
          "dynamic_friction": {
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "restitution": {
            "format": "double",
            "type": "number"
          },
          "static_friction": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "static_friction",
          "dynamic_friction",
          "restitution"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `material.contact` returns.",
    "properties": {
      "contact": {
        "anyOf": [
          {
            "$ref": "#/$defs/MaterialContact"
          },
          {
            "type": "null"
          }
        ],
        "description": "Its contact properties now; null when cleared."
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "material": {
        "description": "The material's name.",
        "type": "string"
      }
    },
    "required": [
      "material",
      "contact"
    ],
    "title": "MaterialContactResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
