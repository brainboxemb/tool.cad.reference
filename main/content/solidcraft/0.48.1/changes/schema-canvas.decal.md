{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "canvas.decal — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-canvas.decal.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/canvas.decal.md)

[Current command](../commands/canvas.decal.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /anyOf ` | ` [{"required": ["data"]}, {"required": ["path"]}] ` | **Not present** |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/data ` | `` {"default": null, "description": "The image itself, a PNG, JPEG or SVG, as base64. Wins over `path`.", "type": ["string", "null"]} `` | **Not present** |
| ` /properties/path/description ` | `` "A PNG, JPEG or SVG file to read (not blank, under 4096 characters). Used when `data` is\nnot given." `` | ` "The PNG, JPEG or SVG file to read (not blank, under 4096 characters)." ` |
| ` /required ` | ` ["face"] ` | ` ["path", "face"] ` |

#### Value pair 2: ` /description `

**0.45.0**

```json
"Put an image on a planar face of the model, like a sticker, kept in the design and written to\na URDF export as a textured visual of its component's link. Give the image as `path` or as\nbase64 `data`; PNG, JPEG and SVG are taken, up to 16 MiB, an SVG drawn into a PNG. The image\ngoes into the active component. One undo step."
```

**0.48.1**

```json
"Put an image on a planar face of the model, like a sticker, kept in the design and written to\na URDF export as a textured visual of its component's link. Give the image file as `path`;\nPNG, JPEG and SVG are taken, up to 16 MiB, an SVG drawn into a PNG. The image\ngoes into the active component. One undo step."
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/CanvasFrame/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
