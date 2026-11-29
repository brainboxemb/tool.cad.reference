{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "view.pick — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-view.pick.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/view.pick.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "PickRay": {
        "additionalProperties": false,
        "description": "One world-space ray.",
        "properties": {
          "dir": {
            "description": "Its direction (any length but zero).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "origin": {
            "description": "Where the ray starts, in world millimetres.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          }
        },
        "required": [
          "origin",
          "dir"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "The rays to answer, and the app's pixel parameters, which only the running app can answer.",
    "properties": {
      "all": {
        "description": "Every body each ray meets, nearest first, not only the nearest.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "edge_px": {
        "description": "How near a pixel an edge counts: the running app's.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "edges": {
        "description": "Edges and vertices near a pixel: the running app's.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "frame": {
        "description": "The pixels' frame (`window` or `model`): the running app's.",
        "type": [
          "string",
          "null"
        ]
      },
      "height": {
        "description": "A model render's height for its pixels: the running app's.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "include_ghosted": {
        "description": "Ghosted bodies: the running app's.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "pixels": {
        "description": "Screenshot pixels: answered only by the running app.",
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "rays": {
        "description": "World rays, answered in order.",
        "items": {
          "$ref": "#/$defs/PickRay"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "width": {
        "description": "A model render's width for its pixels: the running app's.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "title": "ViewPickParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "One entry per ray, in order: `null` where the ray meets nothing, a hit\n(`body`, `face`, `point`, `normal`, `depth`, with `edge` or `vertex` where the ray passes\nthrough one, and `occurrence`, `occurrence_name`, `component` for a placed part's body), or\nwith `all` a list of hits nearest first.",
    "properties": {
      "frame": {
        "description": "`rays`: the answers are of world rays, not of a view.",
        "type": "string"
      },
      "hits": {
        "description": "One entry per ray.",
        "items": true,
        "type": "array"
      }
    },
    "required": [
      "frame",
      "hits"
    ],
    "title": "ViewPickResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
