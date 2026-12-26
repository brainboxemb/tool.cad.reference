{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.move — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.move.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.move.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/Move3 ` | See value pair 1 | See value pair 1 |
| ` /$defs/Point3 ` | See value pair 2 | See value pair 2 |
| ` /$defs/SpatialMoveParams ` | See value pair 3 | See value pair 3 |
| ` /not ` | **Not present** | ` {"anyOf": [{"required": ["spatial", "translate"]}, {"required": ["spatial", "angle"]}, {"required": ["spatial", "center"]}, {"required": ["spatial", "z"]}]} ` |
| ` /properties/spatial ` | See value pair 5 | See value pair 5 |
| ` /properties/z/description ` | ` "How far along the sketch's normal, in mm, within 1 km: in a 3D sketch the moved lines\nand fit-point splines (or their copies) become drawn 3D curves that far off the plane.\nDefault: 0." ` | ` "How far along the sketch's normal, in mm, within 1 km: in a 3D sketch the moved lines,\narcs, circles and fit-point splines (or their copies) become drawn 3D curves that far off\nthe plane, a circle staying one exact circle. Default: 0." ` |

#### Value pair 1: ` /$defs/Move3 `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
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
        },
        "z": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        }
      },
      "required": [
        "x",
        "y",
        "z"
      ],
      "type": "object"
    }
  ],
  "description": "A move in mm, how far along X, Y and Z: [x, y, z] or {\"x\", \"y\", \"z\"}."
}
```

#### Value pair 2: ` /$defs/Point3 `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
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
        },
        "z": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        }
      },
      "required": [
        "x",
        "y",
        "z"
      ],
      "type": "object"
    }
  ],
  "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
}
```

#### Value pair 3: ` /$defs/SpatialMoveParams `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "Translation and pivot are in world millimetres. The rotation is in degrees, first about\nworld X, then Y, then Z through `center`, followed by `translate`.",
  "properties": {
    "center": {
      "$ref": "#/$defs/Point3",
      "description": "The world pivot [x, y, z] in mm. Default: the world origin."
    },
    "rotation": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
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
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "Right-handed turns about world X, Y and Z in degrees. Default: zero."
    },
    "translate": {
      "$ref": "#/$defs/Move3",
      "description": "The world offset [dx, dy, dz] in mm, applied after rotation. Default: zero."
    }
  },
  "type": "object"
}
```

#### Value pair 5: ` /properties/spatial `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "$ref": "#/$defs/SpatialMoveParams",
  "description": "Rigid world-space Move/Copy, instead of `translate`, `angle`, `center` and `z`.\nOff-plane results become 3D curves. A move releases their planar constraints;\na copy keeps the originals and their constraints."
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/promoted ` | **Not present** | ` {"description": "Planar entities converted to 3D curves by the spatial form, or the new IDs of their\ncopies. Already drawn 3D curves are not listed here. Absent for the legacy form.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /properties/removed_constraints ` | **Not present** | ` {"description": "Number of released planar constraints for the spatial form. A copy releases none.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
