{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "parts.seats — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-parts.seats.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/parts.seats.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "BorePick": {
        "properties": {
          "body": {
            "type": "string"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "point": {
            "$ref": "#/$defs/Point3"
          },
          "type": {
            "$ref": "#/$defs/BorePickKind"
          }
        },
        "required": [
          "type",
          "body",
          "index",
          "point"
        ],
        "type": "object"
      },
      "BorePickKind": {
        "enum": [
          "edge",
          "face"
        ],
        "type": "string"
      },
      "Point3": {
        "anyOf": [
          {
            "items": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "y": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "z": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              }
            },
            "required": [
              "x",
              "y",
              "z"
            ],
            "type": "object"
          }
        ],
        "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Resolve bore picks before placing custom hardware. Each pick names its world body.",
    "properties": {
      "countersunk_shank_diameter": {
        "default": null,
        "description": "Major shank diameter in mm for a 90-degree countersunk head.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "picks": {
        "items": {
          "$ref": "#/$defs/BorePick"
        },
        "maxItems": 1000,
        "minItems": 1,
        "type": "array"
      }
    },
    "required": [
      "picks"
    ],
    "title": "PartsSeatsParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "BoreOrigin": {
        "properties": {
          "body": {
            "type": "string"
          },
          "circle": {
            "type": "string"
          },
          "end": {
            "type": "string"
          },
          "occurrence": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "path": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          }
        },
        "required": [
          "body",
          "occurrence",
          "circle",
          "end"
        ],
        "type": "object"
      },
      "BoreSeat": {
        "properties": {
          "normal": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "origin": {
            "$ref": "#/$defs/BoreOrigin",
            "description": "Use as the host side of joint.create."
          },
          "pick_index": {
            "description": "Index of the first pick of this hole.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "point": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "shank_offset": {
            "description": "From the bore end to the shank/head junction along the outward normal, in mm.",
            "format": "double",
            "type": "number"
          },
          "x_dir": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          }
        },
        "required": [
          "pick_index",
          "origin",
          "point",
          "normal",
          "x_dir",
          "shank_offset"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "seats": {
        "items": {
          "$ref": "#/$defs/BoreSeat"
        },
        "type": "array"
      }
    },
    "required": [
      "seats"
    ],
    "title": "PartsSeats",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
