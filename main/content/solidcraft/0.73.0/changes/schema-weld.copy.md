{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.copy — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-weld.copy.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.copy.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "Direction3": {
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
        "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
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
      },
      "WeldMirrorPlane": {
        "additionalProperties": false,
        "description": "A plane to mirror a weld about: through `point`, square to `normal`.",
        "properties": {
          "normal": {
            "$ref": "#/$defs/Direction3"
          },
          "point": {
            "$ref": "#/$defs/Point3"
          }
        },
        "required": [
          "point",
          "normal"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Copy a weld moved by an offset or mirrored about a plane, onto the same or other parts\n(#24180 W59): each of its picks found again where its point lands.",
    "properties": {
      "id": {
        "description": "The weld to copy.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "mirror": {
        "anyOf": [
          {
            "$ref": "#/$defs/WeldMirrorPlane"
          },
          {
            "type": "null"
          }
        ],
        "description": "The copy mirrored about this plane."
      },
      "offset": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "type": "null"
          }
        ],
        "description": "[x, y, z] mm: the copy moved by this."
      },
      "parts": {
        "additionalProperties": {
          "type": "string"
        },
        "default": {},
        "description": "Part names to put in place of the weld's own, `{\"Web\": \"Web 2\"}`; a part not named stays.",
        "type": "object"
      }
    },
    "required": [
      "id"
    ],
    "title": "WeldCopyParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The copy made.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "id": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "notes": {
        "description": "What the builder tells of the copy's bead, as weld.create's `notes`.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "number": {
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "id",
      "number"
    ],
    "title": "WeldCopied",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
