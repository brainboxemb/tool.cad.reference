{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.datum_system.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-annotation.datum_system.list.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.datum_system.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Which model frames to read for `annotation.datum_system.list`.",
    "properties": {
      "component": {
        "default": null,
        "description": "Omit for all components. Zero is the root.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "title": "DatumSystemListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "DatumMember": {
        "description": "One reference in precedence order, with the modifier on that reference.",
        "oneOf": [
          {
            "properties": {
              "datum": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "status": {
                "const": "resolved",
                "type": "string"
              }
            },
            "required": [
              "status",
              "datum"
            ],
            "type": "object"
          },
          {
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "status": {
                "const": "missing",
                "type": "string"
              }
            },
            "required": [
              "status"
            ],
            "type": "object"
          },
          {
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "status": {
                "const": "ambiguous",
                "type": "string"
              }
            },
            "required": [
              "status"
            ],
            "type": "object"
          }
        ],
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "letters": {
            "type": "string"
          },
          "material": {
            "$ref": "#/$defs/MaterialParam"
          }
        },
        "required": [
          "letters",
          "material"
        ],
        "type": "object"
      },
      "DatumSystem": {
        "description": "Frames sharing exactly this ordered list of datum features and modifiers.",
        "properties": {
          "component": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "datums": {
            "items": {
              "$ref": "#/$defs/DatumMember"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "frames": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          }
        },
        "required": [
          "component",
          "datums",
          "frames"
        ],
        "type": "object"
      },
      "MaterialParam": {
        "description": "A material modifier, or none.",
        "oneOf": [
          {
            "const": "none",
            "description": "No modifier: the standard's default.",
            "type": "string"
          },
          {
            "const": "maximum",
            "description": "Maximum material (Ⓜ).",
            "type": "string"
          },
          {
            "const": "least",
            "description": "Least material (Ⓛ).",
            "type": "string"
          }
        ]
      },
      "UnresolvedFrame": {
        "description": "A frame that cannot be assigned to a system without guessing.",
        "properties": {
          "component": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "datums": {
            "items": {
              "$ref": "#/$defs/DatumMember"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "frame": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "component",
          "frame",
          "datums"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `annotation.datum_system.list` returns. Frames without references use no system.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "systems": {
        "items": {
          "$ref": "#/$defs/DatumSystem"
        },
        "type": "array"
      },
      "unresolved": {
        "items": {
          "$ref": "#/$defs/UnresolvedFrame"
        },
        "type": "array"
      }
    },
    "required": [
      "systems",
      "unresolved"
    ],
    "title": "DatumSystemListResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
