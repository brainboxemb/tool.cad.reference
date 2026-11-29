{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "canvas.insert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-canvas.insert.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/canvas.insert.md)

[Current command](../commands/canvas.insert.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /anyOf ` | ` [{"required": ["data"]}, {"required": ["path"]}] ` | **Not present** |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/data ` | `` {"default": null, "description": "The image itself, a PNG, JPEG or SVG, as base64. Wins over `path`.", "type": ["string", "null"]} `` | **Not present** |
| ` /properties/path/description ` | `` "A PNG, JPEG or SVG file to read (not blank, under 4096 characters). Used when `data` is\nnot given." `` | ` "The PNG, JPEG or SVG file to read (not blank, under 4096 characters)." ` |
| ` /required ` | **Not present** | ` ["path"] ` |

#### Value pair 2: ` /description `

**0.45.0**

```json
"Place an image on a plane as a reference to trace, kept in the design. Give the image as\n`path` or as base64 `data`; PNG, JPEG and SVG are taken, up to 16 MiB, an SVG drawn into a\nPNG. The image goes into the active component. One undo step."
```

**0.48.1**

```json
"Place an image on a plane as a reference to trace, kept in the design. Give the image file as\n`path`; PNG, JPEG and SVG are taken, up to 16 MiB, an SVG drawn into a\nPNG. The image goes into the active component. One undo step."
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/CanvasFrame/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
