{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.export",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.export.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.export.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.export.json)

## Input JSON Schema

Write one sheet of the open drawing to a file, or return it; a PDF can hold several sheets.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` colour ` | [` ExportColour `](#input-json-schema-type-exportcolour) | No | PNG only: how it stores its pixels (grey when not given). |  |
| ` dpi ` | ` number ` | No | PNG only: its resolution in dots per inch, 25 to 2400 (the sheet's own when not given). | format: ` "double" ` |
| ` format ` | [` ExportFormat `](#input-json-schema-type-exportformat) | No | The file format (svg when not given). | default: ` "svg" ` |
| ` line_colours ` | [` LineColours `](#input-json-schema-type-linecolours) | No | Your own colours for kinds of line, used when \`lines\` is kinds; each kind not given keeps SolidCraft's. | default: ` {} ` |
| ` lines ` | [` ExportLines `](#input-json-schema-type-exportlines) | No | How the lines are coloured on white paper (all black when not given; \`kinds\` for each kind in its own colour). A blue paper, a grey or black and white PNG and a DXF are one ink either way. | default: ` "black" ` |
| ` new_file ` | ` boolean ` | No | With a path, refuse an existing destination when true (false when not given). | default: ` false ` |
| ` paper ` | [` ExportPaper `](#input-json-schema-type-exportpaper) | No | The paper (white when not given), which the lines, dimensions and text suit. A blue paper's PNG is rgb. | default: ` "white" ` |
| ` path ` | ` string ` | No | The file to write, ending in the format's extension. Required for a PNG or PDF; an SVG's or DXF's text is in the reply when not given. |  |
| ` sheet ` | ` string ` | No | The sheet, by id or name. A PDF given neither this nor \`sheets\` holds every sheet. |  |
| ` sheets ` | ` array ` of (` string `) | No | PDF only: the sheets, by id or name, one page each in this order. |  |
| ` stamp ` | ` boolean ` | No | PDF, SVG and PNG: draw a small provenance line in the sheet's bottom left corner (the design's name, the drawing revision, a short design ID and provenance hash, and the signer when the saved design is signed) and, in a PDF or SVG, carry the full values as metadata, for \`file.verify\_export\`. Default: true for a PDF, false for an SVG or PNG; refused for DXF. |  |
| ` text ` | [` ExportText `](#input-json-schema-type-exporttext) | No | PDF only: how its text is written (text when not given). |  |


### Structure: ` sheets `

- ` Array item ` — ` string `

### Referenced types

#### Input JSON Schema type ExportColour

` "grey" ` \| ` "black_white" ` \| ` "rgb" ` \| ` "transparent" `

How a sheet PNG stores its pixels.

- ` oneOf 1 ` — ` "grey" `: 8-bit greyscale on white paper.
- ` oneOf 2 ` — ` "black_white" `: One bit a pixel, black or white, every line at least a pixel wide.
- ` oneOf 3 ` — ` "rgb" `: 24-bit colour on white paper.
- ` oneOf 4 ` — ` "transparent" `: 32-bit colour, the paper transparent.

#### Input JSON Schema type ExportFormat

` string ` \| ` "pdf" ` \| ` "dxf" `

A sheet export's file format.

- ` oneOf 1 ` — ` string `: enum: ` ["svg", "png"] `
- ` oneOf 2 ` — ` "pdf" `: Vector, at the sheet's paper size, one page a sheet.
- ` oneOf 3 ` — ` "dxf" `: Lines in millimetres, a layer for each kind of line; pictures left out.

#### Input JSON Schema type ExportLines

` "kinds" ` \| ` "black" `

How a sheet file colours its lines on white paper.

- ` oneOf 1 ` — ` "kinds" `: Hidden lines, centre lines, dimension lines and annotation text each in their own colour.
- ` oneOf 2 ` — ` "black" `: Every line in black: the default, as a drawing is printed.

#### Input JSON Schema type ExportPaper

` "white" ` \| ` "blueprint" ` \| ` "prussian_blue" `

The paper a sheet is exported on.

- ` oneOf 1 ` — ` "white" `: White, or in an SVG no background at all.
- ` oneOf 2 ` — ` "blueprint" `: Blue paper, \`#123A76\`, with \`#E2EEFC\` lines.
- ` oneOf 3 ` — ` "prussian_blue" `: Prussian blue paper, \`#003153\`, with \`#E2EEFC\` lines.

#### Input JSON Schema type ExportText

` "text" ` \| ` "outlines" `

How a sheet PDF carries its text.

- ` oneOf 1 ` — ` "text" `: Real text in an embedded font, with a map back to Unicode: it looks as outlines do, and a viewer selects, searches and copies it.
- ` oneOf 2 ` — ` "outlines" `: Glyph outlines only, as earlier versions wrote: the file holds no text.

#### Input JSON Schema type LineColours

` object `

A person's own colour for each kind of line on white paper, as opaque sRGB bytes; a kind not given keeps SolidCraft's (hidden magenta, centre red, dimension lines green, their words blue).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` centre ` | ` array \| null ` | No | Centre lines and other chain lines. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` hidden ` | ` array \| null ` | No | Hidden lines. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` line ` | ` array \| null ` | No | Dimension, extension and leader lines and arrowheads. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` text ` | ` array \| null ` | No | The words and numbers of dimensions, notes and balloons. | minItems: ` 3 `; maxItems: ` 3 ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ExportColour": {
      "description": "How a sheet PNG stores its pixels.",
      "oneOf": [
        {
          "const": "grey",
          "description": "8-bit greyscale on white paper.",
          "type": "string"
        },
        {
          "const": "black_white",
          "description": "One bit a pixel, black or white, every line at least a pixel wide.",
          "type": "string"
        },
        {
          "const": "rgb",
          "description": "24-bit colour on white paper.",
          "type": "string"
        },
        {
          "const": "transparent",
          "description": "32-bit colour, the paper transparent.",
          "type": "string"
        }
      ]
    },
    "ExportFormat": {
      "description": "A sheet export's file format.",
      "oneOf": [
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
    },
    "ExportLines": {
      "description": "How a sheet file colours its lines on white paper.",
      "oneOf": [
        {
          "const": "kinds",
          "description": "Hidden lines, centre lines, dimension lines and annotation text each in their own colour.",
          "type": "string"
        },
        {
          "const": "black",
          "description": "Every line in black: the default, as a drawing is printed.",
          "type": "string"
        }
      ]
    },
    "ExportPaper": {
      "description": "The paper a sheet is exported on.",
      "oneOf": [
        {
          "const": "white",
          "description": "White, or in an SVG no background at all.",
          "type": "string"
        },
        {
          "const": "blueprint",
          "description": "Blue paper, `#123A76`, with `#E2EEFC` lines.",
          "type": "string"
        },
        {
          "const": "prussian_blue",
          "description": "Prussian blue paper, `#003153`, with `#E2EEFC` lines.",
          "type": "string"
        }
      ]
    },
    "ExportText": {
      "description": "How a sheet PDF carries its text.",
      "oneOf": [
        {
          "const": "text",
          "description": "Real text in an embedded font, with a map back to Unicode: it looks as outlines do, and a\nviewer selects, searches and copies it.",
          "type": "string"
        },
        {
          "const": "outlines",
          "description": "Glyph outlines only, as earlier versions wrote: the file holds no text.",
          "type": "string"
        }
      ]
    },
    "LineColours": {
      "additionalProperties": false,
      "description": "A person's own colour for each kind of line on white paper, as opaque sRGB bytes; a kind not\ngiven keeps SolidCraft's (hidden magenta, centre red, dimension lines green, their words blue).",
      "properties": {
        "centre": {
          "description": "Centre lines and other chain lines.",
          "items": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "hidden": {
          "description": "Hidden lines.",
          "items": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "line": {
          "description": "Dimension, extension and leader lines and arrowheads.",
          "items": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "text": {
          "description": "The words and numbers of dimensions, notes and balloons.",
          "items": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Write one sheet of the open drawing to a file, or return it; a PDF can hold several sheets.",
  "properties": {
    "colour": {
      "$ref": "#/$defs/ExportColour",
      "description": "PNG only: how it stores its pixels (grey when not given)."
    },
    "dpi": {
      "description": "PNG only: its resolution in dots per inch, 25 to 2400 (the sheet's own when not given).",
      "format": "double",
      "type": "number"
    },
    "format": {
      "$ref": "#/$defs/ExportFormat",
      "default": "svg",
      "description": "The file format (svg when not given)."
    },
    "line_colours": {
      "$ref": "#/$defs/LineColours",
      "default": {},
      "description": "Your own colours for kinds of line, used when `lines` is kinds; each kind not given keeps\nSolidCraft's."
    },
    "lines": {
      "$ref": "#/$defs/ExportLines",
      "default": "black",
      "description": "How the lines are coloured on white paper (all black when not given; `kinds` for each kind\nin its own colour). A blue paper, a grey or black and white PNG and a DXF are one ink either\nway."
    },
    "new_file": {
      "default": false,
      "description": "With a path, refuse an existing destination when true (false when not given).",
      "type": "boolean"
    },
    "paper": {
      "$ref": "#/$defs/ExportPaper",
      "default": "white",
      "description": "The paper (white when not given), which the lines, dimensions and text suit. A blue paper's\nPNG is rgb."
    },
    "path": {
      "description": "The file to write, ending in the format's extension. Required for a PNG or PDF; an SVG's or\nDXF's text is in the reply when not given.",
      "type": "string"
    },
    "sheet": {
      "description": "The sheet, by id or name. A PDF given neither this nor `sheets` holds every sheet.",
      "type": "string"
    },
    "sheets": {
      "description": "PDF only: the sheets, by id or name, one page each in this order.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "stamp": {
      "description": "PDF, SVG and PNG: draw a small provenance line in the sheet's bottom left corner (the\ndesign's name, the drawing revision, a short design ID and provenance hash, and the signer\nwhen the saved design is signed) and, in a PDF or SVG, carry the full values as metadata,\nfor `file.verify_export`. Default: true for a PDF, false for an SVG or PNG; refused for DXF.",
      "type": "boolean"
    },
    "text": {
      "$ref": "#/$defs/ExportText",
      "description": "PDF only: how its text is written (text when not given)."
    }
  },
  "title": "ExportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.export\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | The document's size in bytes. | minimum: ` 0 `; format: ` "uint" ` |
| ` dimensions ` | ` array ` of ([` SheetSceneDimension `](#output-json-schema-type-sheetscenedimension)) | Yes | Each dimension of a view on the sheet, as \`drawing.scene\` reports it: one that isn't drawn leaves the file written, and says why here. |  |
| ` fills ` | ` array ` of ([` SheetSceneFill `](#output-json-schema-type-sheetscenefill)) | Yes | Each fill and its boundary/expansion status, as drawing.scene reports it. |  |
| ` format ` | [` ExportFormat `](#output-json-schema-type-exportformat) | Yes |  |  |
| ` report ` | [` ExportReport `](#output-json-schema-type-exportreport) | Yes |  |  |
| ` sheet ` | ` string ` | Yes | The sheet, or a PDF's first page's. |  |
| ` sketches ` | ` array ` of ([` SheetSceneSketch `](#output-json-schema-type-sheetscenesketch)) | Yes | Each sheet sketch on the sheet, in id order, as \`drawing.scene\` reports it. |  |
| ` tables ` | ` array ` of ([` SheetSceneTable `](#output-json-schema-type-sheetscenetable)) | Yes | Each table on the sheet, as \`drawing.scene\` reports it: one that isn't drawn leaves the file written, and says why here. |  |
| ` views ` | ` array ` of ([` SheetSceneView `](#output-json-schema-type-sheetsceneview)) | Yes | Each view on the sheet, in id order, as \`drawing.scene\` reports it. |  |
| ` annotation_failures ` | ` array ` of ([` SheetAnnotationFailure `](#output-json-schema-type-sheetannotationfailure)) | No | Centre annotations omitted and why, as \`drawing.scene\` reports them. |  |
| ` balloons ` | ` array ` of ([` SheetSceneBalloon `](#output-json-schema-type-sheetsceneballoon)) | No | Each balloon of a view on the sheet, as \`drawing.scene\` reports it. |  |
| ` dxf ` | ` string \| null ` | No | The DXF's text when no path was given. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` notes ` | ` array ` of ([` SheetSceneNote `](#output-json-schema-type-sheetscenenote)) | No | Each note on the sheet or its views, as \`drawing.scene\` reports it. |  |
| ` out_of_date ` | ` array ` of (` string `) | No | What a deferred drawing wrote as it last was, as \`drawing.scene\` reports it. |  |
| ` outside_sheet ` | ` array ` of ([` Finding `](#output-json-schema-type-finding)) | No | What lies outside the sheets written, as \`drawing.check\` lists it (\`outside\_sheet\`): the file is written all the same. In page order, then by the record each names. |  |
| ` pages ` | ` array ` of (` string `) | No | A PDF's sheets, one page each, in page order. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` path ` | ` string \| null ` | No | The file written, when a path was given. |  |
| ` stamp ` | [` StampReport `](#output-json-schema-type-stampreport) \| ` null ` | No | The provenance stamp the file carries, when it is stamped. |  |
| ` stamp_note ` | ` string \| null ` | No | Why a stamp that was asked for is not in the file: the file is written all the same. |  |
| ` svg ` | ` string \| null ` | No | The SVG's text when no path was given. |  |


### Structure: ` annotation_failures `

- ` Array item ` — [` SheetAnnotationFailure `](#output-json-schema-type-sheetannotationfailure)

### Structure: ` balloons `

- ` Array item ` — [` SheetSceneBalloon `](#output-json-schema-type-sheetsceneballoon)

### Structure: ` dimensions `

- ` Array item ` — [` SheetSceneDimension `](#output-json-schema-type-sheetscenedimension)

### Structure: ` fills `

- ` Array item ` — [` SheetSceneFill `](#output-json-schema-type-sheetscenefill)

### Structure: ` notes `

- ` Array item ` — [` SheetSceneNote `](#output-json-schema-type-sheetscenenote)

### Structure: ` out_of_date `

- ` Array item ` — ` string `

### Structure: ` outside_sheet `

- ` Array item ` — [` Finding `](#output-json-schema-type-finding)

### Structure: ` pages `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sketches `

- ` Array item ` — [` SheetSceneSketch `](#output-json-schema-type-sheetscenesketch)

### Structure: ` stamp `

- ` anyOf 1 ` — [` StampReport `](#output-json-schema-type-stampreport)
- ` anyOf 2 ` — ` null `

### Structure: ` tables `

- ` Array item ` — [` SheetSceneTable `](#output-json-schema-type-sheetscenetable)

### Structure: ` views `

- ` Array item ` — [` SheetSceneView `](#output-json-schema-type-sheetsceneview)

### Referenced types

#### Output JSON Schema type CheckedKind

` string ` \| ` "symbol" ` \| ` "title_block" ` \| ` "view_label" `

What kind of record a finding names.

- ` oneOf 1 ` — ` string `: enum: ` ["view", "sketch", "fill", "dimension", "centre_line", "centre_mark", "balloon", "note", "table", "image", "revision_tag", "feature_frame", "datum_feature", "weld_annotation"] `
- ` oneOf 2 ` — ` "symbol" `: A placed symbol: its id is the placement's.
- ` oneOf 3 ` — ` "title_block" `: A sheet's title block: its id is the sheet's.
- ` oneOf 4 ` — ` "view_label" `: A view's label: its id is the view's.

#### Output JSON Schema type CheckedObject

` object `

The record a finding names.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes |  |  |
| ` kind ` | [` CheckedKind `](#output-json-schema-type-checkedkind) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ExportFormat

` string ` \| ` "pdf" ` \| ` "dxf" `

A sheet export's file format.

- ` oneOf 1 ` — ` string `: enum: ` ["svg", "png"] `
- ` oneOf 2 ` — ` "pdf" `: Vector, at the sheet's paper size, one page a sheet.
- ` oneOf 3 ` — ` "dxf" `: Lines in millimetres, a layer for each kind of line; pictures left out.

#### Output JSON Schema type ExportReport

` object `

What a writer did that the scene didn't say.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` pieces_merged ` | ` integer ` | Yes | Pieces too short for the nanometre grid, merged into the next. | minimum: ` 0 `; format: ` "uint" ` |
| ` widths_snapped ` | ` integer ` | Yes | Stroke widths under half a nanometre, written as one nanometre. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` pictures_left_out ` | ` integer \| null ` | No | A DXF's pictures (shaded views, images), left out: it holds only lines. | minimum: ` 0 `; format: ` "uint" ` |
| ` pixels ` | ` array \| null ` | No | A PNG's width and height in pixels. | minItems: ` 2 `; maxItems: ` 2 ` |


#### Output JSON Schema type Finding

` object `

One thing that makes the drawing wrong or incomplete.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` FindingKind `](#output-json-schema-type-findingkind) | Yes |  |  |
| ` object ` | [` CheckedObject `](#output-json-schema-type-checkedobject) | Yes |  |  |
| ` sheet ` | ` string ` | Yes | The sheet it is on, by id. |  |
| ` why ` | ` string ` | Yes | Why, in words. |  |
| ` cell ` | ` string \| null ` | No | A title block finding's cell, by name. |  |
| ` field ` | ` string \| null ` | No | An empty field, as \`source.key\` (\`component.part\_number\`). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` item ` | ` string \| null ` | No | A parts list row, by item (\`1.2\`). |  |


#### Output JSON Schema type FindingKind

` "lost" ` \| ` "ambiguous" ` \| ` "unmeasurable" ` \| ` "suppressed" ` \| ` "failed" ` \| ` "overridden" ` \| ` "out_of_date" ` \| ` "nothing_shown" ` \| ` "empty_field" ` \| ` "text_too_long" ` \| ` "not_ballooned" ` \| ` "outside_sheet" ` \| ` "overlapping_tables" ` \| ` "overlapping_views" ` \| ` "missing_datum" ` \| ` "invalid_frame" ` \| ` "duplicate_datum" ` \| ` "other_configuration" `

What a finding is. A closed list: a new kind is a change of this schema, so a script can rely on the set.

- ` oneOf 1 ` — ` "lost" `: A dimension, balloon, note or placed symbol whose reference isn't found.
- ` oneOf 2 ` — ` "ambiguous" `: One whose reference is found more than once.
- ` oneOf 3 ` — ` "unmeasurable" `: A dimension whose references are found but can't be measured.
- ` oneOf 4 ` — ` "suppressed" `: One whose reference is on a suppressed feature.
- ` oneOf 5 ` — ` "failed" `: A dimension, centre annotation or view that can't be worked out, a flat pattern view that leaves its perforations' holes out, a cut body a section view draws unhatched, a table the sheet doesn't draw, or a refused sheet note.
- ` oneOf 6 ` — ` "overridden" `: A dimension whose text hides its value, or a title block cell whose typed text hides one.
- ` oneOf 7 ` — ` "out_of_date" `: A view or dimension the sheet shows as it last was.
- ` oneOf 8 ` — ` "nothing_shown" `: A view with nothing to measure.
- ` oneOf 9 ` — ` "empty_field" `: A title block's field with no value, or a placed symbol's.
- ` oneOf 10 ` — ` "text_too_long" `: A title block cell whose text is too long for it, even in the smallest letters: it prints smaller than those, or cut in a drawing an older release saved.
- ` oneOf 11 ` — ` "not_ballooned" `: A parts list row no balloon points at.
- ` oneOf 12 ` — ` "outside_sheet" `: A view outside its sheet's drawing space or over its title block, a table that reaches past that space, or another object off the paper.
- ` oneOf 13 ` — ` "overlapping_tables" `: A balloon, note or placed symbol drawn over a parts list.
- ` oneOf 14 ` — ` "overlapping_views" `: A view whose boundary shares paper area with another view on its sheet, or a dimension, note, placed symbol or parts list drawn over a view.
- ` oneOf 15 ` — ` "missing_datum" `: A feature control frame naming a datum letter no datum feature on the drawing has.
- ` oneOf 16 ` — ` "invalid_frame" `: A feature control frame whose grammar the drawing's standard or its pick refuses.
- ` oneOf 17 ` — ` "duplicate_datum" `: A datum feature whose letters another datum feature has too.
- ` oneOf 18 ` — ` "other_configuration" `: A title block's mass or material, or a parts list's quantity, mass or material, that is the active configuration's while every view on the sheet shows another one, where it differs.

#### Output JSON Schema type LinesStatsResult

` object `

What working out the lines cost, as the view DXF reports it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` occlusion_ms ` | ` number ` | Yes |  | format: ` "double" ` |
| ` prepare_ms ` | ` number ` | Yes |  | format: ` "double" ` |
| ` projection_ms ` | ` number ` | Yes |  | format: ` "double" ` |
| ` segments ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` shared_meshes ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` triangles ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SheetAnnotationFailure

` object `

A centre annotation omitted from the scene and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | ` string ` | Yes |  |  |
| ` object ` | ` string ` | Yes |  |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SheetSceneBalloon

` object `

One balloon of a view on the sheet: where the edge its arrow ends on stands with the model, in \`drawing.dimension.inspect\`'s words; what it reads of its parts list, in \`drawing.balloon.inspect\`'s words, and its number when it has one; and whether it is in the scene, with why not, or what of it is left out.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` balloon ` | ` string ` | Yes |  |  |
| ` drawn ` | ` boolean ` | Yes |  |  |
| ` row_status ` | ` string ` | Yes | \`ok\`, \`no\_list\`, \`not\_found\`, \`reference\`, \`no\_row\` or \`unread\` (its list's design can't be read). |  |
| ` status ` | ` string ` | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` item ` | ` string \| null ` | No |  |  |
| ` why ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type SheetSceneDimension

` object `

One dimension of a view on the sheet: where it stands with the model, in \`drawing.dimension.inspect\`'s words, and whether its lines are in the scene, with why not.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimension ` | ` string ` | Yes |  |  |
| ` drawn ` | ` boolean ` | Yes |  |  |
| ` status ` | ` string ` | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` why ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type SheetSceneFill

` object `

A fill retains its saved last region when its exact boundary is lost. Failed expansion draws nothing. Both conditions prevent export.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fill ` | ` string ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes |  |  |
| ` status ` | ` string ` | Yes |  | enum: ` ["drawn", "lost_boundary", "failed"] ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type SheetSceneHatch

` object `

One body's hatching in a section view: its lines' angle on paper (45 or 135 degrees) and spacing, or painted solid when its cut faces are too thin to hatch.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_deg ` | ` number ` | Yes |  | format: ` "double" ` |
| ` body ` | ` string ` | Yes |  |  |
| ` filled ` | ` boolean ` | Yes |  |  |
| ` spacing_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` strokes ` | ` integer ` | Yes | How many hatch lines it drew: none when it is filled. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SheetSceneLabel

` object `

A view's label on the sheet: whether it is in the scene, with why not, or why its text is left out.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drawn ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` why ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type SheetSceneNote

` object `

One note of the sheet: on a view (or what it shows) or on the sheet itself; where what it points at stands with the model, in \`drawing.dimension.inspect\`'s words (ok when it points at nothing); and whether it is in the scene, with why not, or what of it is left out.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drawn ` | ` boolean ` | Yes |  |  |
| ` note ` | ` string ` | Yes |  |  |
| ` status ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` view ` | ` string \| null ` | No | The view it moves with; none for a note on the sheet. |  |
| ` why ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type SheetSceneSketch

` object `

One sheet sketch, in id order. \`drawn\` admits exact scene geometry; a selected writer can still refuse that geometry. A failed sketch draws nothing and reports why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | ` string ` | Yes |  |  |
| ` status ` | ` string ` | Yes |  | enum: ` ["drawn", "failed"] ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type SheetSceneTable

` object `

One table on the sheet: \`ok\`, or \`failed\` when it can't be read or laid out, and whether its lines are in the scene, with why not. The rest of the sheet still draws.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drawn ` | ` boolean ` | Yes |  |  |
| ` status ` | ` string ` | Yes |  |  |
| ` table ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` why ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type SheetSceneView

` object `

One view on the sheet: \`drawn\`, \`placeholder\` (nothing to measure, so no lines) or \`failed\`, with why. A drawn view can say why too, as a note does: its position names joints that are gone, or a flat pattern view leaves its perforations' holes out.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` status ` | ` string ` | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` hatches ` | ` array ` of ([` SheetSceneHatch `](#output-json-schema-type-sheetscenehatch)) | No | A section view's hatching, one entry per body it cut, in the order the view shows them. |  |
| ` label ` | [` SheetSceneLabel `](#output-json-schema-type-sheetscenelabel) \| ` null ` | No | Its label, when it draws one (a view placed apart from its projection place). |  |
| ` reason ` | ` string \| null ` | No |  |  |
| ` stats ` | [` LinesStatsResult `](#output-json-schema-type-linesstatsresult) \| ` null ` | No | What working out its lines cost, when they were. |  |


#### Output JSON Schema type StampReport

` object `

What a provenance stamp says, as an export carries it. Digests are SHA-256 in lowercase hex.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` design ` | ` string ` | Yes | The design's name. |  |
| ` design_hash ` | ` string ` | Yes | The design's content fingerprint: SHA-256 of its document and every authoritative part, the content a signature binds (caches, previews and signatures left out). |  |
| ` version ` | ` string ` | Yes | The SolidCraft version that wrote the export. |  |
| ` drawing ` | ` string \| null ` | No | The drawing the export shows (drawing exports only). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` line ` | ` string \| null ` | No | The line drawn on the sheet (drawing exports only). It names the signer by name and the last 8 hex digits of its key's fingerprint, never the user id's email address. |  |
| ` provenance_head ` | ` string \| null ` | No | The SHA-256 of the newest record of the design's provenance chain, when it had one. |  |
| ` revision ` | ` string \| null ` | No | The drawing's newest revision when it was exported. |  |
| ` signer ` | ` string \| null ` | No | Who signed exactly the content exported: an OpenPGP user id, or a key's short id. |  |
| ` signer_fingerprint ` | ` string \| null ` | No | That signer's key fingerprint. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CheckedKind": {
      "description": "What kind of record a finding names.",
      "oneOf": [
        {
          "enum": [
            "view",
            "sketch",
            "fill",
            "dimension",
            "centre_line",
            "centre_mark",
            "balloon",
            "note",
            "table",
            "image",
            "revision_tag",
            "feature_frame",
            "datum_feature",
            "weld_annotation"
          ],
          "type": "string"
        },
        {
          "const": "symbol",
          "description": "A placed symbol: its id is the placement's.",
          "type": "string"
        },
        {
          "const": "title_block",
          "description": "A sheet's title block: its id is the sheet's.",
          "type": "string"
        },
        {
          "const": "view_label",
          "description": "A view's label: its id is the view's.",
          "type": "string"
        }
      ]
    },
    "CheckedObject": {
      "description": "The record a finding names.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "kind": {
          "$ref": "#/$defs/CheckedKind"
        }
      },
      "required": [
        "kind",
        "id"
      ],
      "type": "object"
    },
    "ExportFormat": {
      "description": "A sheet export's file format.",
      "oneOf": [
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
    },
    "ExportReport": {
      "description": "What a writer did that the scene didn't say.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "pictures_left_out": {
          "description": "A DXF's pictures (shaded views, images), left out: it holds only lines.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "pieces_merged": {
          "description": "Pieces too short for the nanometre grid, merged into the next.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "pixels": {
          "description": "A PNG's width and height in pixels.",
          "items": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "widths_snapped": {
          "description": "Stroke widths under half a nanometre, written as one nanometre.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "widths_snapped",
        "pieces_merged"
      ],
      "type": "object"
    },
    "Finding": {
      "description": "One thing that makes the drawing wrong or incomplete.",
      "properties": {
        "cell": {
          "description": "A title block finding's cell, by name.",
          "type": [
            "string",
            "null"
          ]
        },
        "field": {
          "description": "An empty field, as `source.key` (`component.part_number`).",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "item": {
          "description": "A parts list row, by item (`1.2`).",
          "type": [
            "string",
            "null"
          ]
        },
        "kind": {
          "$ref": "#/$defs/FindingKind"
        },
        "object": {
          "$ref": "#/$defs/CheckedObject"
        },
        "sheet": {
          "description": "The sheet it is on, by id.",
          "type": "string"
        },
        "why": {
          "description": "Why, in words.",
          "type": "string"
        }
      },
      "required": [
        "kind",
        "sheet",
        "object",
        "why"
      ],
      "type": "object"
    },
    "FindingKind": {
      "description": "What a finding is. A closed list: a new kind is a change of this schema, so a script can rely\non the set.",
      "oneOf": [
        {
          "const": "lost",
          "description": "A dimension, balloon, note or placed symbol whose reference isn't found.",
          "type": "string"
        },
        {
          "const": "ambiguous",
          "description": "One whose reference is found more than once.",
          "type": "string"
        },
        {
          "const": "unmeasurable",
          "description": "A dimension whose references are found but can't be measured.",
          "type": "string"
        },
        {
          "const": "suppressed",
          "description": "One whose reference is on a suppressed feature.",
          "type": "string"
        },
        {
          "const": "failed",
          "description": "A dimension, centre annotation or view that can't be worked out, a flat pattern view that leaves its\nperforations' holes out, a cut body a section view draws unhatched, a table the sheet doesn't draw, or a refused sheet note.",
          "type": "string"
        },
        {
          "const": "overridden",
          "description": "A dimension whose text hides its value, or a title block cell whose typed text hides one.",
          "type": "string"
        },
        {
          "const": "out_of_date",
          "description": "A view or dimension the sheet shows as it last was.",
          "type": "string"
        },
        {
          "const": "nothing_shown",
          "description": "A view with nothing to measure.",
          "type": "string"
        },
        {
          "const": "empty_field",
          "description": "A title block's field with no value, or a placed symbol's.",
          "type": "string"
        },
        {
          "const": "text_too_long",
          "description": "A title block cell whose text is too long for it, even in the smallest letters: it prints smaller than\nthose, or cut in a drawing an older release saved.",
          "type": "string"
        },
        {
          "const": "not_ballooned",
          "description": "A parts list row no balloon points at.",
          "type": "string"
        },
        {
          "const": "outside_sheet",
          "description": "A view outside its sheet's drawing space or over its title block, a table that reaches past\nthat space, or another object off the paper.",
          "type": "string"
        },
        {
          "const": "overlapping_tables",
          "description": "A balloon, note or placed symbol drawn over a parts list.",
          "type": "string"
        },
        {
          "const": "overlapping_views",
          "description": "A view whose boundary shares paper area with another view on its sheet, or a dimension, note,\nplaced symbol or parts list drawn over a view.",
          "type": "string"
        },
        {
          "const": "missing_datum",
          "description": "A feature control frame naming a datum letter no datum feature on the drawing has.",
          "type": "string"
        },
        {
          "const": "invalid_frame",
          "description": "A feature control frame whose grammar the drawing's standard or its pick refuses.",
          "type": "string"
        },
        {
          "const": "duplicate_datum",
          "description": "A datum feature whose letters another datum feature has too.",
          "type": "string"
        },
        {
          "const": "other_configuration",
          "description": "A title block's mass or material, or a parts list's quantity, mass or material, that is the active\nconfiguration's while every view on the sheet shows another one, where it differs.",
          "type": "string"
        }
      ]
    },
    "LinesStatsResult": {
      "description": "What working out the lines cost, as the view DXF reports it.",
      "properties": {
        "bodies": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occlusion_ms": {
          "format": "double",
          "type": "number"
        },
        "prepare_ms": {
          "format": "double",
          "type": "number"
        },
        "projection_ms": {
          "format": "double",
          "type": "number"
        },
        "segments": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "shared_meshes": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "triangles": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "bodies",
        "shared_meshes",
        "triangles",
        "segments",
        "prepare_ms",
        "projection_ms",
        "occlusion_ms"
      ],
      "type": "object"
    },
    "SheetAnnotationFailure": {
      "description": "A centre annotation omitted from the scene and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "type": "string"
        },
        "object": {
          "type": "string"
        },
        "reason": {
          "type": "string"
        },
        "view": {
          "type": "string"
        }
      },
      "required": [
        "object",
        "view",
        "kind",
        "reason"
      ],
      "type": "object"
    },
    "SheetSceneBalloon": {
      "description": "One balloon of a view on the sheet: where the edge its arrow ends on stands with the model, in\n`drawing.dimension.inspect`'s words; what it reads of its parts list, in\n`drawing.balloon.inspect`'s words, and its number when it has one; and whether it is in the scene,\nwith why not, or what of it is left out.",
      "properties": {
        "balloon": {
          "type": "string"
        },
        "drawn": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "item": {
          "type": [
            "string",
            "null"
          ]
        },
        "row_status": {
          "description": "`ok`, `no_list`, `not_found`, `reference`, `no_row` or `unread` (its list's design can't be read).",
          "type": "string"
        },
        "status": {
          "type": "string"
        },
        "view": {
          "type": "string"
        },
        "why": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "balloon",
        "view",
        "status",
        "row_status",
        "drawn"
      ],
      "type": "object"
    },
    "SheetSceneDimension": {
      "description": "One dimension of a view on the sheet: where it stands with the model, in\n`drawing.dimension.inspect`'s words, and whether its lines are in the scene, with why not.",
      "properties": {
        "dimension": {
          "type": "string"
        },
        "drawn": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "status": {
          "type": "string"
        },
        "view": {
          "type": "string"
        },
        "why": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "dimension",
        "view",
        "status",
        "drawn"
      ],
      "type": "object"
    },
    "SheetSceneFill": {
      "additionalProperties": false,
      "description": "A fill retains its saved last region when its exact boundary is lost.\nFailed expansion draws nothing. Both conditions prevent export.",
      "properties": {
        "fill": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "type": [
            "string",
            "null"
          ]
        },
        "sketch": {
          "type": "string"
        },
        "status": {
          "enum": [
            "drawn",
            "lost_boundary",
            "failed"
          ],
          "type": "string"
        }
      },
      "required": [
        "fill",
        "sketch",
        "status"
      ],
      "type": "object"
    },
    "SheetSceneHatch": {
      "description": "One body's hatching in a section view: its lines' angle on paper (45 or 135 degrees) and\nspacing, or painted solid when its cut faces are too thin to hatch.",
      "properties": {
        "angle_deg": {
          "format": "double",
          "type": "number"
        },
        "body": {
          "type": "string"
        },
        "filled": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "spacing_mm": {
          "format": "double",
          "type": "number"
        },
        "strokes": {
          "description": "How many hatch lines it drew: none when it is filled.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "body",
        "angle_deg",
        "spacing_mm",
        "filled",
        "strokes"
      ],
      "type": "object"
    },
    "SheetSceneLabel": {
      "description": "A view's label on the sheet: whether it is in the scene, with why not, or why its text is left out.",
      "properties": {
        "drawn": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "why": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "drawn"
      ],
      "type": "object"
    },
    "SheetSceneNote": {
      "description": "One note of the sheet: on a view (or what it shows) or on the sheet itself; where what it points\nat stands with the model, in `drawing.dimension.inspect`'s words (ok when it points at nothing);\nand whether it is in the scene, with why not, or what of it is left out.",
      "properties": {
        "drawn": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "note": {
          "type": "string"
        },
        "status": {
          "type": "string"
        },
        "view": {
          "description": "The view it moves with; none for a note on the sheet.",
          "type": [
            "string",
            "null"
          ]
        },
        "why": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "note",
        "status",
        "drawn"
      ],
      "type": "object"
    },
    "SheetSceneSketch": {
      "additionalProperties": false,
      "description": "One sheet sketch, in id order. `drawn` admits exact scene geometry; a selected writer can\nstill refuse that geometry. A failed sketch draws nothing and reports why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "type": [
            "string",
            "null"
          ]
        },
        "sketch": {
          "type": "string"
        },
        "status": {
          "enum": [
            "drawn",
            "failed"
          ],
          "type": "string"
        }
      },
      "required": [
        "sketch",
        "status"
      ],
      "type": "object"
    },
    "SheetSceneTable": {
      "description": "One table on the sheet: `ok`, or `failed` when it can't be read or laid out, and whether its lines\nare in the scene, with why not. The rest of the sheet still draws.",
      "properties": {
        "drawn": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "status": {
          "type": "string"
        },
        "table": {
          "type": "string"
        },
        "why": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "table",
        "status",
        "drawn"
      ],
      "type": "object"
    },
    "SheetSceneView": {
      "description": "One view on the sheet: `drawn`, `placeholder` (nothing to measure, so no lines) or `failed`,\nwith why. A drawn view can say why too, as a note does: its position names joints that are gone, or\na flat pattern view leaves its perforations' holes out.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hatches": {
          "description": "A section view's hatching, one entry per body it cut, in the order the view shows them.",
          "items": {
            "$ref": "#/$defs/SheetSceneHatch"
          },
          "type": "array"
        },
        "label": {
          "anyOf": [
            {
              "$ref": "#/$defs/SheetSceneLabel"
            },
            {
              "type": "null"
            }
          ],
          "description": "Its label, when it draws one (a view placed apart from its projection place)."
        },
        "reason": {
          "type": [
            "string",
            "null"
          ]
        },
        "stats": {
          "anyOf": [
            {
              "$ref": "#/$defs/LinesStatsResult"
            },
            {
              "type": "null"
            }
          ],
          "description": "What working out its lines cost, when they were."
        },
        "status": {
          "type": "string"
        },
        "view": {
          "type": "string"
        }
      },
      "required": [
        "view",
        "status"
      ],
      "type": "object"
    },
    "StampReport": {
      "description": "What a provenance stamp says, as an export carries it. Digests are SHA-256 in lowercase hex.",
      "properties": {
        "design": {
          "description": "The design's name.",
          "type": "string"
        },
        "design_hash": {
          "description": "The design's content fingerprint: SHA-256 of its document and every authoritative part,\nthe content a signature binds (caches, previews and signatures left out).",
          "type": "string"
        },
        "drawing": {
          "description": "The drawing the export shows (drawing exports only).",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "line": {
          "description": "The line drawn on the sheet (drawing exports only). It names the signer by name and the\nlast 8 hex digits of its key's fingerprint, never the user id's email address.",
          "type": [
            "string",
            "null"
          ]
        },
        "provenance_head": {
          "description": "The SHA-256 of the newest record of the design's provenance chain, when it had one.",
          "type": [
            "string",
            "null"
          ]
        },
        "revision": {
          "description": "The drawing's newest revision when it was exported.",
          "type": [
            "string",
            "null"
          ]
        },
        "signer": {
          "description": "Who signed exactly the content exported: an OpenPGP user id, or a key's short id.",
          "type": [
            "string",
            "null"
          ]
        },
        "signer_fingerprint": {
          "description": "That signer's key fingerprint.",
          "type": [
            "string",
            "null"
          ]
        },
        "version": {
          "description": "The SolidCraft version that wrote the export.",
          "type": "string"
        }
      },
      "required": [
        "design",
        "design_hash",
        "version"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.export` returns.",
  "properties": {
    "annotation_failures": {
      "description": "Centre annotations omitted and why, as `drawing.scene` reports them.",
      "items": {
        "$ref": "#/$defs/SheetAnnotationFailure"
      },
      "type": "array"
    },
    "balloons": {
      "description": "Each balloon of a view on the sheet, as `drawing.scene` reports it.",
      "items": {
        "$ref": "#/$defs/SheetSceneBalloon"
      },
      "type": "array"
    },
    "bytes": {
      "description": "The document's size in bytes.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "dimensions": {
      "description": "Each dimension of a view on the sheet, as `drawing.scene` reports it: one that isn't drawn\nleaves the file written, and says why here.",
      "items": {
        "$ref": "#/$defs/SheetSceneDimension"
      },
      "type": "array"
    },
    "dxf": {
      "description": "The DXF's text when no path was given.",
      "type": [
        "string",
        "null"
      ]
    },
    "fills": {
      "description": "Each fill and its boundary/expansion status, as drawing.scene reports it.",
      "items": {
        "$ref": "#/$defs/SheetSceneFill"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "$ref": "#/$defs/ExportFormat"
    },
    "notes": {
      "description": "Each note on the sheet or its views, as `drawing.scene` reports it.",
      "items": {
        "$ref": "#/$defs/SheetSceneNote"
      },
      "type": "array"
    },
    "out_of_date": {
      "description": "What a deferred drawing wrote as it last was, as `drawing.scene` reports it.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "outside_sheet": {
      "description": "What lies outside the sheets written, as `drawing.check` lists it (`outside_sheet`): the\nfile is written all the same. In page order, then by the record each names.",
      "items": {
        "$ref": "#/$defs/Finding"
      },
      "type": "array"
    },
    "pages": {
      "description": "A PDF's sheets, one page each, in page order.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The file written, when a path was given.",
      "type": [
        "string",
        "null"
      ]
    },
    "report": {
      "$ref": "#/$defs/ExportReport"
    },
    "sheet": {
      "description": "The sheet, or a PDF's first page's.",
      "type": "string"
    },
    "sketches": {
      "description": "Each sheet sketch on the sheet, in id order, as `drawing.scene` reports it.",
      "items": {
        "$ref": "#/$defs/SheetSceneSketch"
      },
      "type": "array"
    },
    "stamp": {
      "anyOf": [
        {
          "$ref": "#/$defs/StampReport"
        },
        {
          "type": "null"
        }
      ],
      "description": "The provenance stamp the file carries, when it is stamped."
    },
    "stamp_note": {
      "description": "Why a stamp that was asked for is not in the file: the file is written all the same.",
      "type": [
        "string",
        "null"
      ]
    },
    "svg": {
      "description": "The SVG's text when no path was given.",
      "type": [
        "string",
        "null"
      ]
    },
    "tables": {
      "description": "Each table on the sheet, as `drawing.scene` reports it: one that isn't drawn leaves the file\nwritten, and says why here.",
      "items": {
        "$ref": "#/$defs/SheetSceneTable"
      },
      "type": "array"
    },
    "views": {
      "description": "Each view on the sheet, in id order, as `drawing.scene` reports it.",
      "items": {
        "$ref": "#/$defs/SheetSceneView"
      },
      "type": "array"
    }
  },
  "required": [
    "sheet",
    "format",
    "bytes",
    "report",
    "views",
    "dimensions",
    "tables",
    "sketches",
    "fills"
  ],
  "title": "ExportResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sheet: id or name; format?: svg (default) | png | pdf | dxf (millimetres, layers VISIBLE, THIN, HIDDEN, DASHED, TEXT and FILL, each entity at its line's weight; pictures are left out and counted in report.pictures_left_out); pdf only: text?: text (default: real text in an embedded font, selectable and searchable, with the same look) | outlines (glyph outlines only, no text in the file), sheets?: [id or name, ...], one page each in that order (a pdf given neither sheet nor sheets holds every sheet, in the drawing's order), each page the sheet's paper size, its lines and text vector, shaded views and images embedded; path?: a file with the format's extension, required for png and pdf (else the reply holds an svg's or dxf's text, at most 64 MiB); new_file?: true refuses an existing destination (default false); png only: dpi?: 25 to 2400 (default the sheet's own), colour?: grey (default) | black_white | rgb | transparent; paper?: white (default) | blueprint | prussian_blue, whose png is rgb; lines?: black (default: one ink for every line and word, black on white paper) | kinds (on white paper, each kind in its own colour: a view's hidden lines magenta; a view's chain lines, centre marks and centre lines red; the lines, leaders and arrowheads of dimensions, notes, balloons, feature control frames and datum feature symbols green; their words, and the words of centre annotations and view labels, blue; other lines, fills and words stay black); line_colours?: {hidden?, centre?, line?, text?}, each [r, g, b] as sRGB bytes 0 to 255, your own colour for that kind in place of SolidCraft's, read only when lines is kinds (a kind not given keeps SolidCraft's; another key is refused); lines and line_colours change nothing on a blue paper, in a grey or black_white png or in a dxf; stamp?: bool (pdf, svg and png; default true for pdf, false for svg and png; refused for dxf): a small provenance line in each sheet's bottom left corner, or above its title block where the line would run into it (`<design> | Rev <revision> | ID <12 hex> | Prov <12 hex> | Signed: <signer's name> (key <last 8 hex of its fingerprint>)`, never the user id's email address; `Unsigned` for a design with no signature), on a PROVENANCE layer, and in a pdf (XMP and Info entries) or svg (<metadata>) the full design hash, provenance head, drawing, revision, signer fingerprint and SolidCraft version, which file.verify_export checks → {sheet, pages? (a pdf's sheets), format, bytes, path | svg | dxf, report: {widths_snapped, pieces_merged, pixels?: [width, height], pictures_left_out?}, stamp?: {design, drawing?, revision?, design_hash, provenance_head?, signer?, signer_fingerprint?, version, line}, stamp_note? (why a stamp asked for is not in the file), views: [{view, status: drawn|placeholder|failed, reason?, stats?}]}. The sheet as drawing.scene draws it: its drawing border, each image on it, then each view's lines, then centre annotations, parts lists and revision tables, then its title block's lines. Refused, naming them, while any view or sketch on the sheet failed or any fill failed or lost its boundary or any image won't decode; a placeholder view draws nothing. Omitted centre annotations are listed in annotation_failures with their reasons. What lies outside a sheet written is listed in outside_sheet: [{kind: outside_sheet, sheet, object: {kind, id}, why}], as drawing.check lists it for those sheets, in page order (a view outside its sheet's drawing space or over its title block; a dimension, centre annotation, balloon, image or table off the paper); the file is written all the same. A view of another configuration evaluates a copy of the design; the design is unchanged.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "export",
  "id": "drawing.export",
  "label": "Export Sheet",
  "panel": "OUTPUT",
  "params": "sheet: id or name; format?: svg (default) | png | pdf | dxf (millimetres, layers VISIBLE, THIN, HIDDEN, DASHED, TEXT and FILL, each entity at its line's weight; pictures are left out and counted in report.pictures_left_out); pdf only: text?: text (default: real text in an embedded font, selectable and searchable, with the same look) | outlines (glyph outlines only, no text in the file), sheets?: [id or name, ...], one page each in that order (a pdf given neither sheet nor sheets holds every sheet, in the drawing's order), each page the sheet's paper size, its lines and text vector, shaded views and images embedded; path?: a file with the format's extension, required for png and pdf (else the reply holds an svg's or dxf's text, at most 64 MiB); new_file?: true refuses an existing destination (default false); png only: dpi?: 25 to 2400 (default the sheet's own), colour?: grey (default) | black_white | rgb | transparent; paper?: white (default) | blueprint | prussian_blue, whose png is rgb; lines?: black (default: one ink for every line and word, black on white paper) | kinds (on white paper, each kind in its own colour: a view's hidden lines magenta; a view's chain lines, centre marks and centre lines red; the lines, leaders and arrowheads of dimensions, notes, balloons, feature control frames and datum feature symbols green; their words, and the words of centre annotations and view labels, blue; other lines, fills and words stay black); line_colours?: {hidden?, centre?, line?, text?}, each [r, g, b] as sRGB bytes 0 to 255, your own colour for that kind in place of SolidCraft's, read only when lines is kinds (a kind not given keeps SolidCraft's; another key is refused); lines and line_colours change nothing on a blue paper, in a grey or black_white png or in a dxf; stamp?: bool (pdf, svg and png; default true for pdf, false for svg and png; refused for dxf): a small provenance line in each sheet's bottom left corner, or above its title block where the line would run into it (`<design> | Rev <revision> | ID <12 hex> | Prov <12 hex> | Signed: <signer's name> (key <last 8 hex of its fingerprint>)`, never the user id's email address; `Unsigned` for a design with no signature), on a PROVENANCE layer, and in a pdf (XMP and Info entries) or svg (<metadata>) the full design hash, provenance head, drawing, revision, signer fingerprint and SolidCraft version, which file.verify_export checks → {sheet, pages? (a pdf's sheets), format, bytes, path | svg | dxf, report: {widths_snapped, pieces_merged, pixels?: [width, height], pictures_left_out?}, stamp?: {design, drawing?, revision?, design_hash, provenance_head?, signer?, signer_fingerprint?, version, line}, stamp_note? (why a stamp asked for is not in the file), views: [{view, status: drawn|placeholder|failed, reason?, stats?}]}. The sheet as drawing.scene draws it: its drawing border, each image on it, then each view's lines, then centre annotations, parts lists and revision tables, then its title block's lines. Refused, naming them, while any view or sketch on the sheet failed or any fill failed or lost its boundary or any image won't decode; a placeholder view draws nothing. Omitted centre annotations are listed in annotation_failures with their reasons. What lies outside a sheet written is listed in outside_sheet: [{kind: outside_sheet, sheet, object: {kind, id}, why}], as drawing.check lists it for those sheets, in page order (a view outside its sheet's drawing space or over its title block; a dimension, centre annotation, balloon, image or table off the paper); the file is written all the same. A view of another configuration evaluates a copy of the design; the design is unchanged.",
  "ribbon": [
    {
      "group": "Output",
      "in_menu": false,
      "label": "Export",
      "tab": "Review"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "DRAWING REVIEW"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | output: modified |
| 0.75.0 | unchanged | output: modified |
| 0.74.0 | unchanged | output: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | unchanged | output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | output: modified |
| 0.50.0 | metadata changed | input: modified, output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
