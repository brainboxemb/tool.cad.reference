{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "canvas.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-canvas.edit.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/canvas.edit.md)

[Current command](../commands/canvas.edit.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/CanvasAnchorParam ` | See value pair 1 | See value pair 1 |
| ` /properties/anchor ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/CanvasAnchorParam `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "additionalProperties": false,
  "description": "The sketch points a canvas's corners follow, as `canvas.edit` reads them.",
  "properties": {
    "bottom_left": {
      "description": "The point at the image's bottom-left corner (its id in that sketch, at most 256 bytes).",
      "type": "string"
    },
    "bottom_right": {
      "description": "The point at the image's bottom-right corner.",
      "type": "string"
    },
    "sketch": {
      "description": "The sketch's feature id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "top_left": {
      "default": null,
      "description": "The point at the image's top-left corner. Left out, the image's height follows its shape.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "sketch",
    "bottom_left",
    "bottom_right"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /properties/anchor `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/CanvasAnchorParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "The sketch points the image's corners follow, or `null` to let its own centre, width and\nangle place it again. An anchored canvas refuses a new centre, width or angle, Calibrate\nand Straighten."
}
```

Native metadata comparison only; runtime compatibility is not verified.
