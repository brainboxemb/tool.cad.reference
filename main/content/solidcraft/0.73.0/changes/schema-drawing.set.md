{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.set.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.set.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DraftingProfileParam ` | See value pair 1 | See value pair 1 |
| ` /properties/profile ` | **Not present** | ` {"$ref": "#/$defs/DraftingProfileParam", "description": "A built-in id or complete profile record, copied into this drawing to format its dimensions."} ` |
| ` /properties/text_height ` | **Not present** | ` {"description": "The height its dimension texts are set at, in millimetres; a dimension may still set its own.", "format": "double", "type": "number"} ` |

#### Value pair 1: ` /$defs/DraftingProfileParam `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "oneOf": [
    {
      "enum": [
        "iso_decimal_point",
        "iso_129_1",
        "asme_y14_5"
      ],
      "type": "string"
    },
    {
      "additionalProperties": false,
      "properties": {
        "angle_decimals": {
          "maximum": 8,
          "minimum": 0,
          "type": "integer"
        },
        "border_zones": {
          "additionalProperties": false,
          "properties": {
            "cap_mm": {
              "maximum": 5000,
              "minimum": 2,
              "type": "number"
            },
            "min_cap_mm": {
              "maximum": 5000,
              "minimum": 2,
              "type": "number"
            },
            "strip_mm": {
              "maximum": 5000,
              "minimum": 1,
              "type": "number"
            },
            "tight_strip_mm": {
              "maximum": 5000,
              "minimum": 1,
              "type": "number"
            }
          },
          "required": [
            "cap_mm",
            "min_cap_mm",
            "strip_mm",
            "tight_strip_mm"
          ],
          "type": [
            "object",
            "null"
          ]
        },
        "edition": {
          "maxLength": 128,
          "type": "string"
        },
        "general_tolerance": {
          "oneOf": [
            {
              "const": "none"
            },
            {
              "additionalProperties": false,
              "properties": {
                "by_decimals": {
                  "additionalProperties": false,
                  "properties": {
                    "angle": {
                      "type": [
                        "number",
                        "null"
                      ]
                    },
                    "linear": {
                      "items": {
                        "additionalProperties": false,
                        "properties": {
                          "decimals": {
                            "maximum": 8,
                            "minimum": 0,
                            "type": "integer"
                          },
                          "deviation": {
                            "type": "number"
                          }
                        },
                        "required": [
                          "decimals",
                          "deviation"
                        ],
                        "type": "object"
                      },
                      "type": "array"
                    },
                    "unit": {
                      "type": "string"
                    }
                  },
                  "required": [
                    "unit",
                    "linear"
                  ],
                  "type": "object"
                }
              },
              "required": [
                "by_decimals"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "by_range": {
                  "additionalProperties": false,
                  "properties": {
                    "angle": {
                      "type": [
                        "number",
                        "null"
                      ]
                    },
                    "ranges": {
                      "items": {
                        "additionalProperties": false,
                        "properties": {
                          "deviation": {
                            "type": "number"
                          },
                          "up_to": {
                            "type": [
                              "number",
                              "null"
                            ]
                          }
                        },
                        "required": [
                          "deviation"
                        ],
                        "type": "object"
                      },
                      "type": "array"
                    },
                    "unit": {
                      "type": "string"
                    }
                  },
                  "required": [
                    "unit",
                    "ranges"
                  ],
                  "type": "object"
                }
              },
              "required": [
                "by_range"
              ],
              "type": "object"
            }
          ]
        },
        "id": {
          "pattern": "^[a-z][a-z0-9_]{0,63}$",
          "type": "string"
        },
        "length_decimals": {
          "maximum": 8,
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "maxLength": 128,
          "minLength": 1,
          "type": "string"
        },
        "number": {
          "additionalProperties": false,
          "properties": {
            "groups": {
              "type": "boolean"
            },
            "leading_zero": {
              "type": "boolean"
            },
            "marker": {
              "enum": [
                "point",
                "comma"
              ]
            },
            "ties": {
              "enum": [
                "half_even",
                "half_away_from_zero"
              ]
            },
            "trailing_zeros": {
              "type": "boolean"
            }
          },
          "type": "object"
        },
        "repeat": {
          "enum": [
            "times",
            "x"
          ]
        },
        "tolerance_decimals": {
          "maximum": 8,
          "minimum": 0,
          "type": "integer"
        },
        "trailing_zeros_outside_mm": {
          "type": "boolean"
        },
        "version": {
          "maximum": 4294967295,
          "minimum": 1,
          "type": "integer"
        }
      },
      "required": [
        "id",
        "version",
        "name",
        "edition",
        "number",
        "length_decimals",
        "angle_decimals",
        "tolerance_decimals",
        "repeat"
      ],
      "type": "object"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
