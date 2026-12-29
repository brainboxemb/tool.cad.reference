{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "frame.member — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-frame.member.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/frame.member.md)

## Input: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /$defs/ProfileCustomParam ` | See value pair 1 | See value pair 1 |
| ` /$defs/ProfileFileParam ` | See value pair 2 | See value pair 2 |
| ` /allOf ` | See value pair 3 | See value pair 3 |
| ` /properties/profile_custom ` | **Not present** | `` {"$ref": "#/$defs/ProfileCustomParam", "description": "The section as embedded exact 2D regions (from the Section Picker or Edit Feature). Give\none of `profile`, `profile_sketch`, `profile_file` or `profile_custom`."} `` |
| ` /properties/profile_file ` | **Not present** | `` {"$ref": "#/$defs/ProfileFileParam", "description": "The section from an external DXF or SolidCraft design/part file. Give one of `profile`,\n`profile_sketch`, `profile_file` or `profile_custom`."} `` |
| ` /properties/profile_sketch/description ` | `` "The section as a sketch: its profiles, in the sketch's own x and y around its origin. It\ncan't be the frame sketch. Give it or `profile`, not both." `` | `` "The section as a sketch: its profiles, in the sketch's own x and y around its origin. It\ncan't be the frame sketch. Give one of `profile`, `profile_sketch`, `profile_file` or `profile_custom`." `` |

#### Value pair 1: ` /$defs/ProfileCustomParam `

**0.76.0**

Not present.

**0.77.0**

```json
{
  "additionalProperties": false,
  "description": "Embedded custom section geometry for `frame.member` (`profile_custom`), as sent by the Section\nPicker dialog and Edit Feature.",
  "properties": {
    "label": {
      "default": null,
      "description": "Optional human-readable label for default member naming.",
      "type": [
        "string",
        "null"
      ]
    },
    "origin": {
      "default": null,
      "description": "Optional provenance metadata from the source DXF or SolidCraft file."
    },
    "regions": {
      "description": "Exact 2D section regions in millimetres around the section's origin.",
      "items": true,
      "type": "array"
    }
  },
  "required": [
    "regions"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/ProfileFileParam `

**0.76.0**

Not present.

**0.77.0**

```json
{
  "additionalProperties": false,
  "description": "An external DXF or SolidCraft file section specification for `frame.member` (`profile_file`).",
  "properties": {
    "file_name": {
      "default": null,
      "description": "Optional display file name when supplying `text`.",
      "type": [
        "string",
        "null"
      ]
    },
    "format": {
      "default": null,
      "description": "Optional explicit file format (`\"dxf\"` or `\"solidcraft\"`).",
      "type": [
        "string",
        "null"
      ]
    },
    "layers": {
      "default": null,
      "description": "For DXF files: optional list of layer names to include.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "path": {
      "default": null,
      "description": "Path to a DXF or SolidCraft design/part file on disk. Give `path` or `text`.",
      "type": [
        "string",
        "null"
      ]
    },
    "regions": {
      "default": null,
      "description": "Enclosed area indices to combine into the frame member section (default: all outer material faces).",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "For SolidCraft files: sketch id or name inside the file."
    },
    "text": {
      "default": null,
      "description": "Inline DXF or JSON design text. Give `text` or `path`.",
      "type": [
        "string",
        "null"
      ]
    },
    "units": {
      "default": null,
      "description": "For DXF files: unit mode (`\"file\"`, `\"mm\"`, `\"in\"`, or `\"cm\"`). Default: `\"file\"`.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "type": "object"
}
```

#### Value pair 3: ` /allOf `

**0.76.0**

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
          },
          "offset": {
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

**0.77.0**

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
          "anyOf": [
            {
              "required": [
                "profile_sketch"
              ]
            },
            {
              "required": [
                "profile_file"
              ]
            },
            {
              "required": [
                "profile_custom"
              ]
            }
          ]
        },
        "required": [
          "profile"
        ]
      },
      {
        "not": {
          "anyOf": [
            {
              "required": [
                "profile"
              ]
            },
            {
              "required": [
                "profile_file"
              ]
            },
            {
              "required": [
                "profile_custom"
              ]
            }
          ]
        },
        "required": [
          "profile_sketch"
        ]
      },
      {
        "not": {
          "anyOf": [
            {
              "required": [
                "profile"
              ]
            },
            {
              "required": [
                "profile_sketch"
              ]
            },
            {
              "required": [
                "profile_custom"
              ]
            }
          ]
        },
        "required": [
          "profile_file"
        ]
      },
      {
        "not": {
          "anyOf": [
            {
              "required": [
                "profile"
              ]
            },
            {
              "required": [
                "profile_sketch"
              ]
            },
            {
              "required": [
                "profile_file"
              ]
            }
          ]
        },
        "required": [
          "profile_custom"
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
          },
          "offset": {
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
