{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.symbol.look — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-weld.symbol.look.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.symbol.look.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "SymbolFont": {
        "oneOf": [
          {
            "enum": [
              "proportional",
              "monospace"
            ],
            "type": "string"
          },
          {
            "additionalProperties": false,
            "description": "An installed font by its family name; a computer without it draws the proportional one.",
            "properties": {
              "named": {
                "type": "string"
              }
            },
            "required": [
              "named"
            ],
            "type": "object"
          }
        ]
      },
      "SymbolLookSchema": {
        "additionalProperties": false,
        "description": "How a weld symbol looks in the 3D view (W79); a part left out takes the design's default, then\nthe view's own.",
        "properties": {
          "colour": {
            "description": "sRGB, each 0 to 255.",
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
          "font": {
            "anyOf": [
              {
                "$ref": "#/$defs/SymbolFont"
              },
              {
                "type": "null"
              }
            ]
          },
          "font_size": {
            "description": "The lettering's height, screen points, 4 to 72; the whole symbol scales with it.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "line_width": {
            "description": "Every line's width, screen points, 0.1 to 10.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          }
        },
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set how weld symbols look in the 3D view (W79): one weld's own look, or with no id the design's\ndefault, which every symbol takes where its own leaves a part unset.",
    "properties": {
      "id": {
        "description": "One weld, by the identity weld.create returned; left out: the design's default.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "look": {
        "anyOf": [
          {
            "$ref": "#/$defs/SymbolLookSchema"
          },
          {
            "type": "null"
          }
        ],
        "default": null,
        "description": "The whole look, replacing the one there; left out or empty: back to the default."
      }
    },
    "title": "WeldSymbolLookParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "SymbolFont": {
        "oneOf": [
          {
            "enum": [
              "proportional",
              "monospace"
            ],
            "type": "string"
          },
          {
            "additionalProperties": false,
            "description": "An installed font by its family name; a computer without it draws the proportional one.",
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "named": {
                "type": "string"
              }
            },
            "required": [
              "named"
            ],
            "type": "object"
          }
        ]
      },
      "SymbolLookSchema": {
        "additionalProperties": false,
        "description": "How a weld symbol looks in the 3D view (W79); a part left out takes the design's default, then\nthe view's own.",
        "properties": {
          "colour": {
            "description": "sRGB, each 0 to 255.",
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
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "font": {
            "anyOf": [
              {
                "$ref": "#/$defs/SymbolFont"
              },
              {
                "type": "null"
              }
            ]
          },
          "font_size": {
            "description": "The lettering's height, screen points, 4 to 72; the whole symbol scales with it.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "line_width": {
            "description": "Every line's width, screen points, 0.1 to 10.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          }
        },
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The look now set; left out: the default.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "id": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "look": {
        "anyOf": [
          {
            "$ref": "#/$defs/SymbolLookSchema"
          },
          {
            "type": "null"
          }
        ]
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "title": "WeldSymbolLooked",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
