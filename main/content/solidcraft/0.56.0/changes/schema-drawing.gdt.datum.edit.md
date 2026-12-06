{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.gdt.datum.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.gdt.datum.edit.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.gdt.datum.edit.md)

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
      "DatumSet": {
        "additionalProperties": false,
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
          "letters": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "type": "object"
      },
      "DrawingDatumFeatureId": {
        "description": "datum feature id, in lowercase Crockford base32",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "datum": {
        "$ref": "#/$defs/DrawingDatumFeatureId"
      },
      "dry_run": {
        "default": false,
        "type": "boolean"
      },
      "set": {
        "$ref": "#/$defs/DatumSet"
      }
    },
    "required": [
      "datum",
      "set"
    ],
    "title": "DatumEditParams",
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
