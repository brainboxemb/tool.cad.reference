{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "canvas.insert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-canvas.insert.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/canvas.insert.md)

[Current command](../commands/canvas.insert.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/FrameAuto ` | **Not present** | `` {"description": "The one word `frame` takes besides true and false.", "enum": ["auto"], "type": "string"} `` |
| ` /$defs/FrameParam ` | See value pair 2 | See value pair 2 |
| ` /description ` | See value pair 3 | See value pair 3 |
| ` /properties/data/description ` | `` "The image itself, a PNG or JPEG, as base64. Wins over `path`." `` | `` "The image itself, a PNG, JPEG or SVG, as base64. Wins over `path`." `` |
| ` /properties/frame ` | See value pair 5 | See value pair 5 |
| ` /properties/path/description ` | `` "A PNG or JPEG file to read (not blank, under 4096 characters). Used when `data` is not\ngiven." `` | `` "A PNG, JPEG or SVG file to read (not blank, under 4096 characters). Used when `data` is\nnot given." `` |
| ` /properties/resolution ` | **Not present** | ` {"default": null, "description": "For an SVG image: the longest side of the PNG it is drawn into, in pixels, 1 to 4096.\nDefault: 1024. A PNG or JPEG is kept as it is.", "format": "double", "type": ["number", "null"]} ` |

#### Value pair 2: ` /$defs/FrameParam `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "anyOf": [
    {
      "description": "Frame the image (true) or not (false).",
      "type": "boolean"
    },
    {
      "$ref": "#/$defs/FrameAuto",
      "description": "Frame it in the sketch being edited when it lies on that sketch's plane."
    }
  ],
  "description": "`frame`: true or false, or `\"auto\"`."
}
```

#### Value pair 3: ` /description `

**0.43.0**

```json
"Place an image on a plane as a reference to trace, kept in the design. Give the image as\n`path` or as base64 `data`; only PNG and JPEG are taken, up to 16 MiB. The image goes into the\nactive component. One undo step."
```

**0.45.0**

```json
"Place an image on a plane as a reference to trace, kept in the design. Give the image as\n`path` or as base64 `data`; PNG, JPEG and SVG are taken, up to 16 MiB, an SVG drawn into a\nPNG. The image goes into the active component. One undo step."
```

#### Value pair 5: ` /properties/frame `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/FrameParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "Tie the image to a construction rectangle drawn exactly around it, as `canvas.frame_sketch`\ndoes: in the sketch being edited (the image must lie on its plane), else in a new sketch.\nDimensions and constraints on that rectangle then place, turn and size the image.\n`\"auto\"`: framed in the sketch being edited only when the image lies on its plane, else a\nfree image (as the image tools place it). Default: false."
}
```

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/frame ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/CanvasFrame"}, {"type": "null"}], "description": "With `frame`: the rectangle the image follows."} `` |

#### Value pair 1: ` /$defs `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "CanvasFrame": {
    "description": "The construction rectangle a framed image follows.",
    "properties": {
      "bottom_left": {
        "description": "The ids of the rectangle's points at the image's bottom-left, bottom-right and top-left\ncorners.",
        "type": "string"
      },
      "bottom_right": {
        "type": "string"
      },
      "name": {
        "description": "That sketch's name.",
        "type": "string"
      },
      "sketch": {
        "description": "The sketch holding it, by feature id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "top_left": {
        "type": "string"
      }
    },
    "required": [
      "sketch",
      "name",
      "bottom_left",
      "bottom_right",
      "top_left"
    ],
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
