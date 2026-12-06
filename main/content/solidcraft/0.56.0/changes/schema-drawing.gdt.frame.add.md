{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.gdt.frame.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.gdt.frame.add.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.gdt.frame.add.md)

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
      "DrawingViewId": {
        "description": "A view's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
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
      "at": {
        "description": "The frame's lower-left corner, in millimetres of paper from the view's centre.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "characteristic": {
        "$ref": "#/$defs/GdtCharacteristic"
      },
      "controls": {
        "$ref": "#/$defs/ControlsParam"
      },
      "datums": {
        "description": "Primary, secondary and tertiary, as many as it has.",
        "items": {
          "$ref": "#/$defs/DatumRefParam"
        },
        "type": "array"
      },
      "diameter": {
        "default": false,
        "description": "A diameter (⌀) zone.",
        "type": "boolean"
      },
      "dry_run": {
        "default": false,
        "description": "Check and answer without adding.",
        "type": "boolean"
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
        "default": null,
        "description": "A projected tolerance zone's height (Ⓟ), ASME position only.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "tolerance_mm": {
        "format": "double",
        "type": "number"
      },
      "view": {
        "$ref": "#/$defs/DrawingViewId"
      }
    },
    "required": [
      "view",
      "controls",
      "at",
      "characteristic",
      "tolerance_mm"
    ],
    "title": "FrameAddParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "attention": {
        "description": "Why it needs attention, each in a sentence: its reference, a datum letter no datum feature\nhas, or a grammar its standard or pick refuses.",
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
      "frame": {
        "type": "string"
      },
      "record": true,
      "standard": {
        "type": "string"
      },
      "status": {
        "description": "Its reference's status: ok, lost, ambiguous, suppressed or failed.",
        "type": "string"
      },
      "text": {
        "description": "`⌖ | ⌀0.1Ⓜ | A | B`, when its grammar stands.",
        "type": [
          "string",
          "null"
        ]
      },
      "view": {
        "type": "string"
      }
    },
    "required": [
      "frame",
      "view",
      "record",
      "standard",
      "status"
    ],
    "title": "FrameResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
