{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.gdt.datum.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.gdt.datum.add.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.gdt.datum.add.md)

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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "at": {
        "description": "The middle of the box's lower side, in millimetres of paper from the view's centre.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "controls": {
        "$ref": "#/$defs/ControlsParam"
      },
      "dry_run": {
        "default": false,
        "type": "boolean"
      },
      "letters": {
        "default": null,
        "description": "One or two capitals without I, O and Q; default: the next free letter.",
        "type": [
          "string",
          "null"
        ]
      },
      "view": {
        "$ref": "#/$defs/DrawingViewId"
      }
    },
    "required": [
      "view",
      "controls",
      "at"
    ],
    "title": "DatumAddParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "attention": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "datum": {
        "type": "string"
      },
      "dry_run": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "frames": {
        "description": "The frames that name its letters.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "letters": {
        "type": "string"
      },
      "record": true,
      "status": {
        "type": "string"
      },
      "view": {
        "type": "string"
      }
    },
    "required": [
      "datum",
      "view",
      "record",
      "letters",
      "status"
    ],
    "title": "DatumResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
