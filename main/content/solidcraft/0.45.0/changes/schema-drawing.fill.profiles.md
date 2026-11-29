{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.fill.profiles — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.fill.profiles.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.fill.profiles.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "sketch": {
        "type": "string"
      }
    },
    "required": [
      "sketch"
    ],
    "title": "ProfileParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Boundary": {
        "additionalProperties": false,
        "properties": {
          "holes": {
            "items": {
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "type": "array"
          },
          "outer": {
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "outer",
          "holes"
        ],
        "type": "object"
      },
      "Profiles": {
        "description": "Current certified whole-profile choices; identities are saved instead of indices.",
        "properties": {
          "boundaries": {
            "items": {
              "$ref": "#/$defs/Boundary"
            },
            "type": "array"
          },
          "uncertified": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "boundaries",
          "uncertified"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "drawing": {
        "type": "string"
      },
      "fill_profiles": {
        "$ref": "#/$defs/Profiles"
      },
      "sketch": {
        "type": "string"
      }
    },
    "required": [
      "drawing",
      "sketch",
      "fill_profiles"
    ],
    "title": "ProfileChoices",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
