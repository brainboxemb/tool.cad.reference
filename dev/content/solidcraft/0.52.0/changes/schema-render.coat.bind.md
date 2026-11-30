{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "render.coat.bind — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-render.coat.bind.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/render.coat.bind.md)

[Current command](../commands/render.coat.bind.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/CoatNumbers/properties/flakes ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FlakeNumbers"}, {"type": "null"}], "description": "Metallic paint flakes under the coat; absent for none."} ` |
| ` /$defs/FlakeNumbers ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/FlakeNumbers `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "additionalProperties": false,
  "description": "Paint flake numbers (docs/render-flakes.md); the handler validates their ranges.",
  "properties": {
    "color": {
      "default": [
        235,
        235,
        235
      ],
      "description": "sRGB color.",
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
    "coverage": {
      "default": 0.4,
      "description": "Share of the surface covered, 0..1.",
      "format": "double",
      "type": "number"
    },
    "depth": {
      "default": 0.3,
      "description": "Depth of the deepest flake in the paint, 0..1.",
      "format": "double",
      "type": "number"
    },
    "metallic": {
      "default": 1.0,
      "format": "double",
      "type": "number"
    },
    "roughness": {
      "default": 0.25,
      "description": "Perceptual roughness, 0.045..1.",
      "format": "double",
      "type": "number"
    },
    "size_mm": {
      "default": 0.1,
      "description": "About the width of one flake, 0.005..10 mm.",
      "format": "double",
      "type": "number"
    },
    "spread": {
      "default": 0.5,
      "description": "Tilt from the surface as a share of 45 degrees, 0..1.",
      "format": "double",
      "type": "number"
    }
  },
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
