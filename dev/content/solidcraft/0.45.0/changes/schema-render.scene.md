{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "render.scene — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-render.scene.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/render.scene.md)

[Current command](../commands/render.scene.md)

## Input: introduced

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` (root) ` | ` null ` | ` {"$schema": "https://json-schema.org/draft/2020-12/schema", "additionalProperties": false, "description": "No parameters: an empty object, as the handlers take it.", "title": "NoParams", "type": "object"} ` |

## Output: introduced

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.43.0**

```json
null
```

**0.45.0**

```json
{
  "$defs": {
    "Bounds": {
      "description": "An axis-aligned box, in world millimetres.",
      "properties": {
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "min": {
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
        "min",
        "max"
      ],
      "type": "object"
    },
    "SceneBody": {
      "description": "One body the renderer would draw.",
      "properties": {
        "bounds": {
          "$ref": "#/$defs/Bounds"
        },
        "color": {
          "description": "Its colour, [r, g, b] from 0 to 255.",
          "items": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "face_appearances": {
          "description": "How many of its faces have an appearance of their own.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name: `body_name` in those commands.",
          "type": "string"
        },
        "opacity": {
          "description": "How opaque it is: 1 is solid.",
          "format": "double",
          "type": "number"
        },
        "ordinal": {
          "description": "Its place in the capture order: `body_index` in the surface and optics commands.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "stable_target": {
          "description": "The stable definition, feature, component or occurrence target the saved bindings use for\nit, or `null` when it has none."
        },
        "triangles": {
          "description": "How many triangles its render mesh has.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "ordinal",
        "name",
        "stable_target",
        "triangles",
        "color",
        "opacity",
        "face_appearances",
        "bounds"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.scene` returns: the product scene, without modelling overlays or mesh data.",
  "properties": {
    "bodies": {
      "items": {
        "$ref": "#/$defs/SceneBody"
      },
      "type": "array"
    },
    "bounds": {
      "anyOf": [
        {
          "$ref": "#/$defs/Bounds"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bounds of every body, or `null` when there is none."
    },
    "overlays": {
      "description": "Always false: modelling overlays (sketches, planes, handles) are never in the scene.",
      "type": "boolean"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "bodies",
    "bounds",
    "overlays"
  ],
  "title": "RenderSceneInfo",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
