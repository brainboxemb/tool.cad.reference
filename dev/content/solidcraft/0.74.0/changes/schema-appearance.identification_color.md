{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "appearance.identification_color — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-appearance.identification_color.html"
}

**Added** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

[Current command](../commands/appearance.identification_color.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "Color": {
        "anyOf": [
          {
            "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*#*(?:[0-9A-Fa-f]{2}|\\+[0-9A-Fa-f]){3}[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
            "type": "string"
          },
          {
            "items": {
              "maximum": 255,
              "minimum": 0,
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          }
        ],
        "description": "A colour: \"#rrggbb\" or [r, g, b] with values 0–255."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Assign an identification colour to exactly one target in the modelling view.",
    "oneOf": [
      {
        "required": [
          "body"
        ]
      },
      {
        "required": [
          "feature"
        ]
      },
      {
        "required": [
          "component"
        ]
      }
    ],
    "properties": {
      "body": {
        "description": "Body name. Placements share the definition's colour.",
        "type": "string"
      },
      "color": {
        "anyOf": [
          {
            "$ref": "#/$defs/Color"
          },
          {
            "type": "null"
          }
        ],
        "description": "Omit or pass null to clear this assignment."
      },
      "component": {
        "description": "Component id, or 0 for the design root.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "feature": {
        "description": "Feature whose surviving faces to mark, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "uniform": {
        "default": false,
        "description": "Cover local colours without removing them. Only for a body or component with a colour.",
        "type": "boolean"
      }
    },
    "title": "IdentificationColorParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "color": {
        "description": "The saved colour, or null when cleared.",
        "items": {
          "format": "uint8",
          "maximum": 255,
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": [
          "array",
          "null"
        ]
      },
      "enabled": {
        "description": "Whether Component Colors is now on.",
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "uniform": {
        "type": "boolean"
      }
    },
    "required": [
      "color",
      "uniform",
      "enabled"
    ],
    "title": "IdentificationColorResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
