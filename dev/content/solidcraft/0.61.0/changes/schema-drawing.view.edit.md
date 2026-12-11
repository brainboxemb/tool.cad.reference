{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.view.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-drawing.view.edit.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.edit.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/DetailBoundaryParam ` | See value pair 1 | See value pair 1 |
| ` /$defs/Point2 ` | See value pair 2 | See value pair 2 |
| ` /$defs/ViewSet/properties/border ` | **Not present** | ` {"default": null, "description": "Whether a detail view draws its region's outline round itself, thin.", "type": "boolean"} ` |
| ` /$defs/ViewSet/properties/boundary ` | **Not present** | `` {"$ref": "#/$defs/DetailBoundaryParam", "description": "A detail view's region on its parent's plane, in model millimetres (give this or `boundary_mm`)."} `` |
| ` /$defs/ViewSet/properties/boundary_mm ` | **Not present** | `` {"$ref": "#/$defs/DetailBoundaryParam", "description": "A detail view's region as drawn round its parent on the sheet, in paper millimetres (give this\nor `boundary`)."} `` |
| ` /$defs/VisualStyle/description ` | ` "How the model draws: visible (the default), visible_hidden, shaded, shaded_visible or shaded_visible_hidden." ` | ` "How the model draws: visible (the default), visible_hidden, shaded, shaded_visible, shaded_visible_hidden or unlit_visible (assigned colours without lighting, with visible edges)." ` |
| ` /$defs/VisualStyle/enum ` | ` ["visible", "visible_hidden", "shaded", "shaded_visible", "shaded_visible_hidden"] ` | ` ["visible", "visible_hidden", "shaded", "shaded_visible", "shaded_visible_hidden", "unlit_visible"] ` |

#### Value pair 1: ` /$defs/DetailBoundaryParam `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "A detail's region: a circle or a rectangle with its sides along x and y.",
  "oneOf": [
    {
      "additionalProperties": false,
      "properties": {
        "circle": {
          "additionalProperties": false,
          "properties": {
            "centre": {
              "$ref": "#/$defs/Point2"
            },
            "radius": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "centre",
            "radius"
          ],
          "type": "object"
        }
      },
      "required": [
        "circle"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "properties": {
        "rectangle": {
          "additionalProperties": false,
          "properties": {
            "max": {
              "$ref": "#/$defs/Point2"
            },
            "min": {
              "$ref": "#/$defs/Point2"
            }
          },
          "required": [
            "min",
            "max"
          ],
          "type": "object"
        }
      },
      "required": [
        "rectangle"
      ],
      "type": "object"
    }
  ]
}
```

#### Value pair 2: ` /$defs/Point2 `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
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
        }
      },
      "required": [
        "x",
        "y"
      ],
      "type": "object"
    }
  ],
  "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
}
```

Native metadata comparison only; runtime compatibility is not verified.
