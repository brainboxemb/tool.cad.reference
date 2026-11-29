{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "frame.member — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-frame.member.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/frame.member.md)

[Current command](../commands/frame.member.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /allOf ` | See value pair 1 | See value pair 1 |
| ` /properties/continuous ` | **Not present** | ` {"default": null, "description": "One member along explicit, ordered tangent lines and circular arcs. Default: false.\nRequires corner None without overrides, fitting, coping, Flip, gap or point pairs.", "type": ["boolean", "null"]} ` |
| ` /properties/lines/description ` | ` "The lines to lay members along, by curve id, one member each. Default: every straight\nline drawn in the sketch that isn't construction, projected or otherwise linked, or of no\nlength." ` | ` "The lines or arcs to lay members along, by curve id. One member each, unless continuous. Default: every straight\nline drawn in the sketch that isn't construction, projected or otherwise linked, or of no\nlength." ` |

#### Value pair 1: ` /allOf `

**0.48.1**

```json
[
  {
    "anyOf": [
      {
        "required": [
          "sketch"
        ]
      },
      {
        "required": [
          "pairs"
        ]
      }
    ]
  },
  {
    "anyOf": [
      {
        "not": {
          "required": [
            "profile_sketch"
          ]
        },
        "required": [
          "profile"
        ]
      },
      {
        "not": {
          "required": [
            "profile"
          ]
        },
        "required": [
          "profile_sketch"
        ]
      }
    ]
  },
  {
    "anyOf": [
      {
        "properties": {
          "groups": {
            "type": "null"
          }
        }
      },
      {
        "properties": {
          "anchor": {
            "type": "null"
          },
          "angle": {
            "type": "null"
          },
          "body_name": {
            "type": "null"
          },
          "lines": {
            "type": "null"
          },
          "locate": {
            "type": "null"
          },
          "mirror": {
            "type": "null"
          }
        },
        "required": [
          "sketch"
        ]
      }
    ]
  },
  {
    "anyOf": [
      {
        "properties": {
          "groups": {
            "maxItems": 1
          }
        }
      },
      {
        "properties": {
          "coped": {
            "enum": [
              false,
              null
            ]
          },
          "corner": {
            "enum": [
              "none",
              null
            ]
          },
          "corners": {
            "maxItems": 0
          },
          "fit_ends": {
            "enum": [
              false,
              null
            ]
          },
          "flip": {
            "enum": [
              false,
              null
            ]
          },
          "gap": {
            "type": "null"
          },
          "pairs": {
            "type": "null"
          }
        }
      }
    ]
  }
]
```

**0.49.0**

```json
[
  {
    "anyOf": [
      {
        "required": [
          "sketch"
        ]
      },
      {
        "required": [
          "pairs"
        ]
      }
    ]
  },
  {
    "anyOf": [
      {
        "not": {
          "required": [
            "profile_sketch"
          ]
        },
        "required": [
          "profile"
        ]
      },
      {
        "not": {
          "required": [
            "profile"
          ]
        },
        "required": [
          "profile_sketch"
        ]
      }
    ]
  },
  {
    "anyOf": [
      {
        "properties": {
          "groups": {
            "type": "null"
          }
        }
      },
      {
        "properties": {
          "anchor": {
            "type": "null"
          },
          "angle": {
            "type": "null"
          },
          "body_name": {
            "type": "null"
          },
          "continuous": {
            "type": "null"
          },
          "lines": {
            "type": "null"
          },
          "locate": {
            "type": "null"
          },
          "mirror": {
            "type": "null"
          }
        },
        "required": [
          "sketch"
        ]
      }
    ]
  },
  {
    "anyOf": [
      {
        "properties": {
          "groups": {
            "maxItems": 1
          }
        }
      },
      {
        "properties": {
          "coped": {
            "enum": [
              false,
              null
            ]
          },
          "corner": {
            "enum": [
              "none",
              null
            ]
          },
          "corners": {
            "maxItems": 0
          },
          "fit_ends": {
            "enum": [
              false,
              null
            ]
          },
          "flip": {
            "enum": [
              false,
              null
            ]
          },
          "gap": {
            "type": "null"
          },
          "pairs": {
            "type": "null"
          }
        }
      }
    ]
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
