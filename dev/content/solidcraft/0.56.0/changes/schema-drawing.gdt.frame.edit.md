{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.gdt.frame.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.gdt.frame.edit.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.gdt.frame.edit.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "ControlsParam": {
        "description": "What a frame controls, or what a datum feature is: `{edge}` a model edge of the view (a face seen\nedge-on shows as one), `{face, end}` a curved face by its outline with the leader's end on paper\nfrom the view's centre, or `{dimension}` a size dimension of the same view.",
        "oneOf": [
          {
            "additionalProperties": false,
            "properties": {
              "edge": {
                "$ref": "#/$defs/DrawingDimensionEdge"
              }
            },
            "required": [
              "edge"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "face": {
                "additionalProperties": false,
                "properties": {
                  "end": {
                    "items": {
                      "format": "double",
                      "type": "number"
                    },
                    "maxItems": 2,
                    "minItems": 2,
                    "type": "array"
                  },
                  "face": {
                    "$ref": "#/$defs/DrawingDimensionFace"
                  }
                },
                "required": [
                  "face",
                  "end"
                ],
                "type": "object"
              }
            },
            "required": [
              "face"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "dimension": {
                "$ref": "#/$defs/DrawingDimensionId"
              }
            },
            "required": [
              "dimension"
            ],
            "type": "object"
          }
        ]
      },
      "DatumRefParam": {
        "additionalProperties": false,
        "description": "One datum compartment: its letters and an optional modifier on the datum.",
        "properties": {
          "letters": {
            "type": "string"
          },
          "material": {
            "anyOf": [
              {
                "$ref": "#/$defs/MaterialParam"
              },
              {
                "type": "null"
              }
            ]
          }
        },
        "required": [
          "letters"
        ],
        "type": "object"
      },
      "DrawingDimensionEdge": {
        "anyOf": [
          {
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "type": "object"
          }
        ],
        "description": "An edge: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top."
      },
      "DrawingDimensionFace": {
        "anyOf": [
          {
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "type": "object"
          }
        ],
        "description": "A face: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's faces as the model lists them), with path? as an edge's."
      },
      "DrawingDimensionId": {
        "description": "A dimension's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      },
      "DrawingFeatureFrameId": {
        "description": "feature control frame id, in lowercase Crockford base32",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      },
      "FrameSet": {
        "additionalProperties": false,
        "description": "A frame's changes: each given field replaces the frame's.",
        "properties": {
          "at": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": [
              "array",
              "null"
            ]
          },
          "characteristic": {
            "anyOf": [
              {
                "$ref": "#/$defs/GdtCharacteristic"
              },
              {
                "type": "null"
              }
            ]
          },
          "controls": {
            "anyOf": [
              {
                "$ref": "#/$defs/ControlsParam"
              },
              {
                "type": "null"
              }
            ]
          },
          "datums": {
            "items": {
              "$ref": "#/$defs/DatumRefParam"
            },
            "type": [
              "array",
              "null"
            ]
          },
          "diameter": {
            "type": [
              "boolean",
              "null"
            ]
          },
          "material": {
            "anyOf": [
              {
                "$ref": "#/$defs/MaterialParam"
              },
              {
                "type": "null"
              }
            ]
          },
          "projected_height_mm": {
            "description": "A height, or 0 to take the projected zone away.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "tolerance_mm": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          }
        },
        "type": "object"
      },
      "GdtCharacteristic": {
        "description": "The geometric characteristic a frame controls",
        "enum": [
          "straightness",
          "flatness",
          "roundness",
          "cylindricity",
          "line_profile",
          "surface_profile",
          "parallelism",
          "perpendicularity",
          "angularity",
          "position",
          "concentricity",
          "symmetry",
          "circular_runout",
          "total_runout"
        ],
        "type": "string"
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "dry_run": {
        "default": false,
        "type": "boolean"
      },
      "frame": {
        "$ref": "#/$defs/DrawingFeatureFrameId"
      },
      "set": {
        "$ref": "#/$defs/FrameSet"
      }
    },
    "required": [
      "frame",
      "set"
    ],
    "title": "FrameEditParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "changed": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "dry_run": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "id": {
        "description": "The frame or datum feature changed or removed.",
        "type": "string"
      },
      "needs_attention": {
        "description": "Frames that now need attention because of the change: a datum letter they name is gone, or\nthe standard refuses their grammar.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "id",
      "changed"
    ],
    "title": "ChangeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
