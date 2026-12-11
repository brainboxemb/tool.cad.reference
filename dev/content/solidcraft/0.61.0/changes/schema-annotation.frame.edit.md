{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.frame.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-annotation.frame.edit.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.frame.edit.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
                "$ref": "#/$defs/ModelControlsParam"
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
      },
      "ModelControlsParam": {
        "description": "What a frame controls, or what a datum feature is, on the model: `{face}` a face (the leader\nends where it is picked), `{edge, along?}` an edge (the leader ends `along` it, 0 to 1 from its\nstart; default its middle), or `{dimension}` a size dimension on the same plane (its constraint\nid).",
        "oneOf": [
          {
            "additionalProperties": false,
            "properties": {
              "face": {
                "$ref": "#/$defs/DrawingDimensionFace"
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
              "edge": {
                "additionalProperties": false,
                "properties": {
                  "along": {
                    "default": null,
                    "format": "double",
                    "type": [
                      "number",
                      "null"
                    ]
                  },
                  "edge": {
                    "$ref": "#/$defs/DrawingDimensionEdge"
                  }
                },
                "required": [
                  "edge"
                ],
                "type": "object"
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
              "dimension": {
                "type": "string"
              }
            },
            "required": [
              "dimension"
            ],
            "type": "object"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `annotation.frame.edit` takes.",
    "properties": {
      "dry_run": {
        "default": false,
        "type": "boolean"
      },
      "frame": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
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
    "description": "What edit and delete return.",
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
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "needs_attention": {
        "description": "Frames that now name a letter no datum of their component has: kept, and they need\nattention.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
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
