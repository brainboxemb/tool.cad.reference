{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "canvas.to_sketch — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-canvas.to_sketch.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/canvas.to_sketch.md)

[Current command](../commands/canvas.to_sketch.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/at ` | See value pair 3 | See value pair 3 |
| ` /properties/tolerance ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /$defs `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "Point2": {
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
}
```

#### Value pair 2: ` /description `

**0.49.0**

```json
"Trace a canvas or decal image into a new sketch lying exactly on its plane: the drawing is\ntold from the background, its outlines become lines and cubic splines, and its holes stay\nholes. The picture is read at up to 512 pixels on a side, at most 40 megapixels."
```

**0.50.0**

```json
"Trace a canvas or decal image into a new sketch lying exactly on its plane: the drawing is\ntold from the background, its outlines become lines and cubic splines, and its holes stay\nholes. Give `at` to trace one region of one colour instead (a click-to-pick). The picture is\nread at up to 512 pixels on a side, at most 40 megapixels."
```

#### Value pair 3: ` /properties/at `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/Point2"
    },
    {
      "type": "null"
    }
  ],
  "description": "A point on the canvas's plane, in mm, [x, y] (as `canvas.calibrate` takes them). Given, only\nthe region of the picture around that point is traced: every pixel joined to it whose colour\nis within `tolerance` of the colour there, instead of the drawing told from the background.\nRefused when the point is off the image or the region is none of it or all of it."
}
```

#### Value pair 4: ` /properties/tolerance `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "default": null,
  "description": "With `at`: how far a pixel's colour may differ from the colour at `at` and still be part of\nthe region, from 0 (the same colour only) to 100 (any colour). Default: 20.",
  "format": "double",
  "maximum": 100.0,
  "minimum": 0.0,
  "type": [
    "number",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
