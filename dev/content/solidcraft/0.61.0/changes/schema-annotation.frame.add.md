{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.frame.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-annotation.frame.add.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.frame.add.md)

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
    "description": "What `annotation.frame.add` takes: `drawing.gdt.frame.add`'s parameters on a plane.",
    "properties": {
      "at": {
        "description": "The frame's lower-left corner, in mm on the plane.",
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
        "$ref": "#/$defs/ModelControlsParam"
      },
      "datums": {
        "description": "Primary, secondary and tertiary, as many as it has: letters of datum features of the\nplane's component.",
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
      "plane": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "projected_height_mm": {
        "default": null,
        "description": "A projected tolerance zone's height (Ⓟ).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "tolerance_mm": {
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "plane",
      "controls",
      "at",
      "characteristic",
      "tolerance_mm"
    ],
    "title": "FrameAddParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ReferenceResult": {
        "description": "One face or edge an annotation references.",
        "properties": {
          "body": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "kind": {
            "description": "`face` or `edge`.",
            "type": "string"
          },
          "name": {
            "type": "string"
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
          "kind",
          "body",
          "name"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "A frame or a datum, as add, inspect and the list give it.",
    "properties": {
      "attention": {
        "description": "Why it needs attention: a lost reference, a datum letter no datum has, a grammar the standard\nor pick refuses, a repeated letter.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "component": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "dry_run": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "frames": {
        "description": "A datum's: the frames that name its letters.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "id": {
        "description": "Its id; a dimension's constraint id."
      },
      "kind": {
        "description": "`frame`, `datum` or `dimension`.",
        "type": "string"
      },
      "plane": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "record": {
        "description": "The record as saved."
      },
      "references": {
        "description": "The persistent names of the faces and edges it references, as `model.faces` gives them.",
        "items": {
          "$ref": "#/$defs/ReferenceResult"
        },
        "type": "array"
      },
      "status": {
        "description": "`ok`, `ambiguous`, `suppressed`, `failed` or `lost`: lost annotations are kept.",
        "type": "string"
      },
      "text": {
        "description": "A frame's text (`⌖ ⌀0.1 Ⓜ | A | B | C`), a datum's letters, a dimension's tolerance.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "kind",
      "id",
      "plane",
      "component",
      "record",
      "references",
      "status"
    ],
    "title": "ItemResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
