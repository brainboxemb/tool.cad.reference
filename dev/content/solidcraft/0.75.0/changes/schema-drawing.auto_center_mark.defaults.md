{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.auto_center_mark.defaults — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.auto_center_mark.defaults.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.auto_center_mark.defaults.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "KindsParams": {
        "additionalProperties": false,
        "description": "Which automatic centre marks and lines are drawn. One left out keeps its value.",
        "properties": {
          "axes": {
            "default": null,
            "description": "Centre lines of round features seen from the side.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "bolt_circles": {
            "default": null,
            "description": "Circles through holes laid evenly round one circle.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "holes": {
            "default": null,
            "description": "Marks on round holes.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "max_radius_mm": {
            "default": null,
            "description": "The largest radius that gets a mark, in model millimetres; 0 for no upper limit.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "min_arc_deg": {
            "default": null,
            "description": "The least angle an arc short of a whole circle covers to get a mark, in degrees; 360 for\nwhole circles only.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "min_radius_mm": {
            "default": null,
            "description": "The smallest radius that gets a mark, in model millimetres.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "patterns": {
            "default": null,
            "description": "Centre lines through the rows and columns of holes laid out as a rectangular grid.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "rounds": {
            "default": null,
            "description": "Marks on other round edges: bosses, rims, fillets' arcs.",
            "type": [
              "boolean",
              "null"
            ]
          }
        },
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "kinds": {
        "anyOf": [
          {
            "$ref": "#/$defs/KindsParams"
          },
          {
            "type": "null"
          }
        ],
        "description": "The kinds the drawing's views follow when neither they nor a parent set their own."
      },
      "new_views": {
        "default": null,
        "description": "Whether new views start with automatic centre marks: a base view on, a view made from\nanother as its parent has them.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "DefaultsParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "changed": {
        "description": "The settings this call changed.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "kinds": {
        "description": "The kinds the drawing's views follow, as `KindsParams` names them, the largest radius\nabsent for no upper limit."
      },
      "new_views": {
        "type": "boolean"
      },
      "own": {
        "description": "Whether the drawing keeps a rule of its own; false: the default, saved as nothing.",
        "type": "boolean"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "new_views",
      "kinds",
      "own",
      "changed"
    ],
    "title": "DefaultsResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
