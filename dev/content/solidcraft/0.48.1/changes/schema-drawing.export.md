{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-drawing.export.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.export.md)

[Current command](../commands/drawing.export.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/ExportFormat/enum ` | ` ["svg", "png", "dxf"] ` | **Not present** |
| ` /$defs/ExportFormat/oneOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/ExportFormat/type ` | ` "string" ` | **Not present** |
| ` /description ` | ` "Write one sheet of the open drawing to a file, or return it." ` | ` "Write one sheet of the open drawing to a file, or return it; a PDF can hold several sheets." ` |
| ` /properties/format/description ` | ` "The file format (svg when not given). DXF is not supported yet." ` | ` "The file format (svg when not given)." ` |
| ` /properties/path/description ` | ` "The file to write, ending in the format's extension (the reply holds the document when\nnot given)." ` | ` "The file to write, ending in the format's extension. Required for a PNG or PDF; an SVG's or\nDXF's text is in the reply when not given." ` |
| ` /properties/sheet/description ` | ` "The sheet, by id or name." ` | `` "The sheet, by id or name. A PDF given neither this nor `sheets` holds every sheet." `` |
| ` /properties/sheets ` | **Not present** | ` {"description": "PDF only: the sheets, by id or name, one page each in this order.", "items": {"type": "string"}, "type": "array"} ` |
| ` /required ` | ` ["sheet"] ` | **Not present** |

#### Value pair 2: ` /$defs/ExportFormat/oneOf `

**0.45.0**

Not present.

**0.48.1**

```json
[
  {
    "enum": [
      "svg",
      "png"
    ],
    "type": "string"
  },
  {
    "const": "pdf",
    "description": "Vector, at the sheet's paper size, one page a sheet.",
    "type": "string"
  },
  {
    "const": "dxf",
    "description": "Lines in millimetres, a layer for each kind of line; pictures left out.",
    "type": "string"
  }
]
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/ExportFormat/enum ` | ` ["svg", "png", "dxf"] ` | **Not present** |
| ` /$defs/ExportFormat/oneOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/ExportFormat/type ` | ` "string" ` | **Not present** |
| ` /$defs/ExportReport/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ExportReport/properties/pictures_left_out ` | **Not present** | ` {"description": "A DXF's pictures (shaded views, images), left out: it holds only lines.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /$defs/LinesStatsResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneBalloon/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneDimension/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneFill/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneHatch/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneLabel/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneNote/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneSketch/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneTable/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SheetSceneView/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/data ` | ` {"description": "The document as base64 when no path was given and it is binary (PNG).", "type": ["string", "null"]} ` | **Not present** |
| ` /properties/dxf ` | **Not present** | ` {"description": "The DXF's text when no path was given.", "type": ["string", "null"]} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/pages ` | **Not present** | ` {"description": "A PDF's sheets, one page each, in page order.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/sheet/description ` | **Not present** | ` "The sheet, or a PDF's first page's." ` |

#### Value pair 2: ` /$defs/ExportFormat/oneOf `

**0.45.0**

Not present.

**0.48.1**

```json
[
  {
    "enum": [
      "svg",
      "png"
    ],
    "type": "string"
  },
  {
    "const": "pdf",
    "description": "Vector, at the sheet's paper size, one page a sheet.",
    "type": "string"
  },
  {
    "const": "dxf",
    "description": "Lines in millimetres, a layer for each kind of line; pictures left out.",
    "type": "string"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
