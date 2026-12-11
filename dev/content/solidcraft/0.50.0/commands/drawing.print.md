{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.50.0",
  "title": "drawing.print",
  "type": "reference",
  "url": "/solidcraft/0.50.0/commands/drawing.print.html"
}

[Registry JSON](../../../../solidcraft/0.50.0/commands/drawing.print.json) · [Exact engine.describe JSON](../../../../solidcraft/0.50.0/describe/drawing.print.json)

## Input JSON Schema

Print the whole open drawing: its PDF, written to a file or returned.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | No | The .pdf file to write. The app's own print takes the PDF's bytes in-process instead. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Print the whole open drawing: its PDF, written to a file or returned.",
  "properties": {
    "path": {
      "description": "The .pdf file to write. The app's own print takes the PDF's bytes in-process instead.",
      "type": "string"
    }
  },
  "title": "PrintParams",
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
| ` pages ` | ` array ` of (` string `) | No | A PDF's sheets, one page each, in page order. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` path ` | ` string \| null ` | No | The file written, when a path was given. |  |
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

### Structure: ` pages `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sketches `

- ` Array item ` — [` SheetSceneSketch `](#output-json-schema-type-sheetscenesketch)

### Structure: ` tables `

- ` Array item ` — [` SheetSceneTable `](#output-json-schema-type-sheetscenetable)

### Structure: ` views `

- ` Array item ` — [` SheetSceneView `](#output-json-schema-type-sheetsceneview)

### Referenced types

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

One view on the sheet: \`drawn\`, \`placeholder\` (nothing to measure, so no lines) or \`failed\`, with why. A drawn view can say why too, as a note does: its position names joints that are gone.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` status ` | ` string ` | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` hatches ` | ` array ` of ([` SheetSceneHatch `](#output-json-schema-type-sheetscenehatch)) | No | A section view's hatching, one entry per body it cut, in the order the view shows them. |  |
| ` label ` | [` SheetSceneLabel `](#output-json-schema-type-sheetscenelabel) \| ` null ` | No | Its label, when it draws one (a view placed apart from its projection place). |  |
| ` reason ` | ` string \| null ` | No |  |  |
| ` stats ` | [` LinesStatsResult `](#output-json-schema-type-linesstatsresult) \| ` null ` | No | What working out its lines cost, when they were. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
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
      "description": "One view on the sheet: `drawn`, `placeholder` (nothing to measure, so no lines) or `failed`,\nwith why. A drawn view can say why too, as a note does: its position names joints that are gone.",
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
path: a .pdf file → as drawing.export's for a pdf. The whole drawing as one vector PDF for printing, one page per sheet in the drawing's order, each page its sheet's paper size and asking a viewer to print it at actual size (PrintScaling None): drawing.export with format pdf and no sheets named. The window opens it in the system's PDF viewer (a new tab in a browser) to print from there.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "export",
  "id": "drawing.print",
  "label": "Print Drawing",
  "panel": "OUTPUT",
  "params": "path: a .pdf file → as drawing.export's for a pdf. The whole drawing as one vector PDF for printing, one page per sheet in the drawing's order, each page its sheet's paper size and asking a viewer to print it at actual size (PrintScaling None): drawing.export with format pdf and no sheets named. The window opens it in the system's PDF viewer (a new tab in a browser) to print from there.",
  "shortcut": "Ctrl+P",
  "tab": "DRAWING REVIEW"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/drawing.print.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/drawing.print.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.print.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/drawing.print.md) | unchanged | output: modified |
| [0.53.0](../../0.53.0/commands/drawing.print.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.print.md) | metadata changed | output: modified |
| 0.50.0 (current) | unchanged | output: modified |
| [0.49.0](../../0.49.0/commands/drawing.print.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.print.md) | metadata changed | input: introduced, output: introduced |
| [0.45.0](../../0.45.0/commands/drawing.print.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
