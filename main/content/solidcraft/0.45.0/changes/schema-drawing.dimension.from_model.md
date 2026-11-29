{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.dimension.from_model — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.dimension.from_model.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.dimension.from_model.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingViewId": {
        "description": "A view's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Bring the model's own dimensions into a view.",
    "properties": {
      "body": {
        "description": "Only dimensions of this body, by name.",
        "type": "string"
      },
      "feature": {
        "description": "Only this feature's own dimensions and its sketch's, by id or name.",
        "type": "string"
      },
      "sketch": {
        "description": "Only this sketch's dimensions, by id or name.",
        "type": "string"
      },
      "view": {
        "$ref": "#/$defs/DrawingViewId"
      }
    },
    "required": [
      "view"
    ],
    "title": "FromModelParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Added": {
        "description": "A model dimension brought in.",
        "properties": {
          "dimension": {
            "description": "The new dimension, by id.",
            "type": "string"
          },
          "from": {
            "$ref": "#/$defs/ModelSource"
          }
        },
        "required": [
          "dimension",
          "from"
        ],
        "type": "object"
      },
      "ModelSource": {
        "description": "A model dimension: a sketch and its constraint's id, or a feature and its parameter's label.",
        "properties": {
          "constraint": {
            "description": "The constraint's id, for a sketch's dimension.",
            "type": [
              "string",
              "null"
            ]
          },
          "feature": {
            "description": "The feature's id, for a feature's parameter.",
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "kind": {
            "$ref": "#/$defs/SourceKind"
          },
          "param": {
            "description": "The parameter's label, for a feature's parameter.",
            "type": [
              "string",
              "null"
            ]
          },
          "sketch": {
            "description": "The sketch's feature id, for a sketch's dimension.",
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          }
        },
        "required": [
          "kind"
        ],
        "type": "object"
      },
      "SkipReason": {
        "description": "Why a model dimension wasn't brought in. A closed list, so a script can act on it.",
        "oneOf": [
          {
            "const": "already_shown",
            "description": "A dimension of the drawing already shows it.",
            "type": "string"
          },
          {
            "const": "not_supported",
            "description": "A kind this command doesn't bring in yet.",
            "type": "string"
          },
          {
            "const": "driven",
            "description": "A driven (reference) sketch dimension.",
            "type": "string"
          },
          {
            "const": "not_face_on",
            "description": "The view doesn't look along the sketch's normal.",
            "type": "string"
          },
          {
            "const": "not_found",
            "description": "What it measures isn't found as one edge, corner or face.",
            "type": "string"
          },
          {
            "const": "not_drawn",
            "description": "The view doesn't draw its body.",
            "type": "string"
          },
          {
            "const": "unmeasurable",
            "description": "The view can't measure it so.",
            "type": "string"
          },
          {
            "const": "value_differs",
            "description": "What it found reads another value.",
            "type": "string"
          },
          {
            "const": "in_component",
            "description": "A sketch in a component placed through an occurrence.",
            "type": "string"
          }
        ]
      },
      "Skipped": {
        "description": "A model dimension left out, and why.",
        "properties": {
          "from": {
            "$ref": "#/$defs/ModelSource"
          },
          "reason": {
            "$ref": "#/$defs/SkipReason"
          },
          "shown_as": {
            "description": "The dimension that already shows it, by id.",
            "type": [
              "string",
              "null"
            ]
          },
          "why": {
            "description": "Why, in words.",
            "type": "string"
          }
        },
        "required": [
          "from",
          "reason",
          "why"
        ],
        "type": "object"
      },
      "SourceKind": {
        "description": "What defines a model dimension. A closed list.",
        "enum": [
          "sketch",
          "feature"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.dimension.from_model` returns, each list in timeline order, then in the sketch's\nown order of dimensions.",
    "properties": {
      "added": {
        "items": {
          "$ref": "#/$defs/Added"
        },
        "type": "array"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "skipped": {
        "items": {
          "$ref": "#/$defs/Skipped"
        },
        "type": "array"
      }
    },
    "required": [
      "added",
      "skipped"
    ],
    "title": "FromModelResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
