{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.scene",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.scene.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.scene.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.scene.json)

## Input JSON Schema

Draw one sheet of the open drawing. Read-only.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sheet ` | ` string ` | Yes | The sheet, by id or name. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draw one sheet of the open drawing. Read-only.",
  "properties": {
    "sheet": {
      "description": "The sheet, by id or name.",
      "type": "string"
    }
  },
  "required": [
    "sheet"
  ],
  "title": "SheetSceneParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.scene\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimensions ` | ` array ` of ([` SheetSceneDimension `](#output-json-schema-type-sheetscenedimension)) | Yes | Each dimension of a view on the sheet, by view and id. |  |
| ` fills ` | ` array ` of ([` SheetSceneFill `](#output-json-schema-type-sheetscenefill)) | Yes | Each authored fill, separately from the owning sketches and views. |  |
| ` objects ` | ` array ` of ([` SheetObjectResult `](#output-json-schema-type-sheetobjectresult)) | Yes | The sheet's border, then each view on it, then each dimension, note, balloon, table and sketch drawn, in paint order: each that is on paper. What draws nothing and has no boundary isn't one. |  |
| ` scene ` | [` SheetPaperScene `](#output-json-schema-type-sheetpaperscene) | Yes |  |  |
| ` sheet ` | ` string ` | Yes |  |  |
| ` sketches ` | ` array ` of ([` SheetSceneSketch `](#output-json-schema-type-sheetscenesketch)) | Yes | Each sheet sketch on the sheet, in id order. |  |
| ` tables ` | ` array ` of ([` SheetSceneTable `](#output-json-schema-type-sheetscenetable)) | Yes | Each table on the sheet, by id. |  |
| ` views ` | ` array ` of ([` SheetSceneView `](#output-json-schema-type-sheetsceneview)) | Yes | Each view on the sheet, in id order. |  |
| ` annotation_failures ` | ` array ` of ([` SheetAnnotationFailure `](#output-json-schema-type-sheetannotationfailure)) | No | Centre annotations omitted and why. |  |
| ` auto_marks ` | ` array ` of ([` SheetAutoMark `](#output-json-schema-type-sheetautomark)) | No | Each automatic centre mark and centre line drawn, in paint order. |  |
| ` balloons ` | ` array ` of ([` SheetSceneBalloon `](#output-json-schema-type-sheetsceneballoon)) | No | Each balloon of a view on the sheet, by view and id. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` notes ` | ` array ` of ([` SheetSceneNote `](#output-json-schema-type-sheetscenenote)) | No | Each note of a view on the sheet, by view and id, then each note on the sheet, by id. |  |
| ` out_of_date ` | ` array ` of (` string `) | No | The views, dimensions, notes, balloons and sketches a deferred drawing shows as they last were. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` tags ` | ` array ` of ([` SheetSceneTag `](#output-json-schema-type-sheetscenetag)) | No | Each revision tag on the sheet, in the drawing's order. |  |


### Structure: ` annotation_failures `

- ` Array item ` — [` SheetAnnotationFailure `](#output-json-schema-type-sheetannotationfailure)

### Structure: ` auto_marks `

- ` Array item ` — [` SheetAutoMark `](#output-json-schema-type-sheetautomark)

### Structure: ` balloons `

- ` Array item ` — [` SheetSceneBalloon `](#output-json-schema-type-sheetsceneballoon)

### Structure: ` dimensions `

- ` Array item ` — [` SheetSceneDimension `](#output-json-schema-type-sheetscenedimension)

### Structure: ` fills `

- ` Array item ` — [` SheetSceneFill `](#output-json-schema-type-sheetscenefill)

### Structure: ` notes `

- ` Array item ` — [` SheetSceneNote `](#output-json-schema-type-sheetscenenote)

### Structure: ` objects `

- ` Array item ` — [` SheetObjectResult `](#output-json-schema-type-sheetobjectresult)

### Structure: ` out_of_date `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sketches `

- ` Array item ` — [` SheetSceneSketch `](#output-json-schema-type-sheetscenesketch)

### Structure: ` tables `

- ` Array item ` — [` SheetSceneTable `](#output-json-schema-type-sheetscenetable)

### Structure: ` tags `

- ` Array item ` — [` SheetSceneTag `](#output-json-schema-type-sheetscenetag)

### Structure: ` views `

- ` Array item ` — [` SheetSceneView `](#output-json-schema-type-sheetsceneview)

### Referenced types

#### Output JSON Schema type BoxResult

` object `

A box on the sheet, in paper millimetres.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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


#### Output JSON Schema type PaperSegment

` object ` \| ` object `



- ` anyOf 1 ` — ` object `
    - ` a ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` b ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "line" ` (required in this object)
- ` anyOf 2 ` — ` object `
    - ` center ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` radius ` — ` number ` (required in this object)
    - ` start ` — ` number ` (required in this object)
    - ` sweep ` — ` number ` (required in this object)
    - ` type ` — ` "arc" ` (required in this object)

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


#### Output JSON Schema type SheetAutoMark

` object `

One automatic centre mark or centre line on the sheet, with the rim that names it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bounds_mm ` | [` BoxResult `](#output-json-schema-type-boxresult) | Yes |  |  |
| ` line ` | ` boolean ` | Yes | A centre line along a round feature's axis, not a mark across a circle. |  |
| ` reference ` | ` not specified ` | Yes | The rim, as \`drawing.auto\_center\_mark.exclude\` takes it in \`reference\`. |  |
| ` view ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SheetObjectResult

` object `

Where one object of the scene sits on paper: the box round what it draws, along its lines' paths (with no lines, its boundary), and a view's boundary.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bounds_mm ` | [` BoxResult `](#output-json-schema-type-boxresult) | Yes |  |  |
| ` kind ` | ` string ` | Yes |  |  |
| ` object ` | ` string ` | Yes |  |  |
| ` boundary_mm ` | [` BoxResult `](#output-json-schema-type-boxresult) \| ` null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SheetPaperScene

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` groups ` | ` array ` of (` object `) | Yes |  |  |
| ` size_mm ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fonts ` | ` array ` of (` object `) | No |  |  |


#### Output JSON Schema type SheetPaperSegment

[` PaperSegment `](#output-json-schema-type-papersegment) \| ` object ` \| ` object ` \| ` object `



- ` anyOf 1 ` — [` PaperSegment `](#output-json-schema-type-papersegment)
- ` anyOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` p0 ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` p1 ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` p2 ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` p3 ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` type ` — ` "cubic" ` (required in this object)
- ` anyOf 3 ` — ` object `
    - ` a ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` apex ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` b ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "conic" ` (required in this object)
    - ` w ` — ` number ` (required in this object): exclusiveMinimum: ` 0 `
- ` anyOf 4 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` n ` — ` integer ` (required in this object): minimum: ` 4 `; maximum: ` 9 `
    - ` p ` — ` array ` of (` array ` of (` number `)) (required in this object): minItems: ` 10 `; maxItems: ` 10 `
        - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `
    - ` type ` — ` "bezier" ` (required in this object)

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


#### Output JSON Schema type SheetSceneTag

` object `

One revision tag on the sheet: whether it is in the scene, with why not, or why its text is left out.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drawn ` | ` boolean ` | Yes |  |  |
| ` tag ` | ` string ` | Yes |  |  |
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


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BoxResult": {
      "description": "A box on the sheet, in paper millimetres.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "min": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "min",
        "max"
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
    "PaperSegment": {
      "anyOf": [
        {
          "additionalProperties": false,
          "properties": {
            "a": {
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "b": {
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "line"
            }
          },
          "required": [
            "type",
            "a",
            "b"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "center": {
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "radius": {
              "type": "number"
            },
            "start": {
              "type": "number"
            },
            "sweep": {
              "type": "number"
            },
            "type": {
              "const": "arc"
            }
          },
          "required": [
            "type",
            "center",
            "radius",
            "start",
            "sweep"
          ],
          "type": "object"
        }
      ]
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
    "SheetAutoMark": {
      "description": "One automatic centre mark or centre line on the sheet, with the rim that names it.",
      "properties": {
        "bounds_mm": {
          "$ref": "#/$defs/BoxResult"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "line": {
          "description": "A centre line along a round feature's axis, not a mark across a circle.",
          "type": "boolean"
        },
        "reference": {
          "description": "The rim, as `drawing.auto_center_mark.exclude` takes it in `reference`."
        },
        "view": {
          "type": "string"
        }
      },
      "required": [
        "view",
        "line",
        "reference",
        "bounds_mm"
      ],
      "type": "object"
    },
    "SheetObjectResult": {
      "description": "Where one object of the scene sits on paper: the box round what it draws, along its lines' paths\n(with no lines, its boundary), and a view's boundary.",
      "properties": {
        "boundary_mm": {
          "anyOf": [
            {
              "$ref": "#/$defs/BoxResult"
            },
            {
              "type": "null"
            }
          ]
        },
        "bounds_mm": {
          "$ref": "#/$defs/BoxResult"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "type": "string"
        },
        "object": {
          "type": "string"
        }
      },
      "required": [
        "object",
        "kind",
        "bounds_mm"
      ],
      "type": "object"
    },
    "SheetPaperScene": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fonts": {
          "items": {
            "additionalProperties": false,
            "properties": {
              "embed": {
                "enum": [
                  "subset",
                  "whole",
                  "outlines"
                ]
              },
              "face": {
                "type": "integer"
              },
              "family": {
                "type": "string"
              },
              "glyphs": {
                "additionalProperties": {
                  "additionalProperties": false,
                  "properties": {
                    "advance": {
                      "type": "integer"
                    },
                    "outline": {
                      "items": {
                        "additionalProperties": false,
                        "properties": {
                          "segs": {
                            "items": {
                              "$ref": "#/$defs/SheetPaperSegment"
                            },
                            "type": "array"
                          }
                        },
                        "required": [
                          "segs"
                        ],
                        "type": "object"
                      },
                      "type": "array"
                    }
                  },
                  "required": [
                    "advance",
                    "outline"
                  ],
                  "type": "object"
                },
                "type": "object"
              },
              "id": {
                "items": {
                  "maximum": 255,
                  "minimum": 0,
                  "type": "integer"
                },
                "maxItems": 32,
                "minItems": 32,
                "type": "array"
              },
              "metrics": {
                "additionalProperties": false,
                "properties": {
                  "ascent": {
                    "type": "integer"
                  },
                  "bbox": {
                    "items": {
                      "type": "integer"
                    },
                    "maxItems": 4,
                    "minItems": 4,
                    "type": "array"
                  },
                  "cap_height": {
                    "type": "integer"
                  },
                  "descent": {
                    "type": "integer"
                  },
                  "flags": {
                    "additionalProperties": false,
                    "properties": {
                      "fixed_pitch": {
                        "type": "boolean"
                      },
                      "italic": {
                        "type": "boolean"
                      },
                      "serif": {
                        "type": "boolean"
                      },
                      "symbolic": {
                        "type": "boolean"
                      }
                    },
                    "required": [
                      "fixed_pitch",
                      "serif",
                      "italic",
                      "symbolic"
                    ],
                    "type": "object"
                  },
                  "italic_angle": {
                    "type": "number"
                  },
                  "stem_v": {
                    "type": "integer"
                  }
                },
                "required": [
                  "ascent",
                  "descent",
                  "cap_height",
                  "bbox",
                  "italic_angle",
                  "flags",
                  "stem_v"
                ],
                "type": "object"
              },
              "num_glyphs": {
                "type": "integer"
              },
              "postscript_name": {
                "type": "string"
              },
              "units_per_em": {
                "type": "integer"
              }
            },
            "required": [
              "id",
              "face",
              "postscript_name",
              "family",
              "embed",
              "num_glyphs",
              "units_per_em",
              "metrics",
              "glyphs"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "groups": {
          "items": {
            "additionalProperties": false,
            "properties": {
              "items": {
                "items": {
                  "anyOf": [
                    {
                      "additionalProperties": false,
                      "properties": {
                        "closed": {
                          "type": "boolean"
                        },
                        "kind": {
                          "const": "stroke"
                        },
                        "path": {
                          "items": {
                            "$ref": "#/$defs/SheetPaperSegment"
                          },
                          "type": "array"
                        },
                        "pattern": {
                          "additionalProperties": false,
                          "properties": {
                            "lengths_mm": {
                              "items": {
                                "exclusiveMinimum": 0,
                                "maximum": 1000.0,
                                "type": "number"
                              },
                              "maxItems": 12,
                              "minItems": 2,
                              "type": "array"
                            },
                            "phase_mm": {
                              "minimum": 0,
                              "type": "number"
                            }
                          },
                          "required": [
                            "lengths_mm",
                            "phase_mm"
                          ],
                          "type": "object"
                        },
                        "width_mm": {
                          "exclusiveMinimum": 0,
                          "type": "number"
                        }
                      },
                      "required": [
                        "kind",
                        "path",
                        "closed",
                        "width_mm"
                      ],
                      "type": "object"
                    },
                    {
                      "additionalProperties": false,
                      "properties": {
                        "kind": {
                          "const": "fill"
                        },
                        "region": {
                          "additionalProperties": false,
                          "properties": {
                            "holes": {
                              "items": {
                                "additionalProperties": false,
                                "properties": {
                                  "segs": {
                                    "items": {
                                      "$ref": "#/$defs/SheetPaperSegment"
                                    },
                                    "type": "array"
                                  }
                                },
                                "required": [
                                  "segs"
                                ],
                                "type": "object"
                              },
                              "type": "array"
                            },
                            "outer": {
                              "additionalProperties": false,
                              "properties": {
                                "segs": {
                                  "items": {
                                    "$ref": "#/$defs/SheetPaperSegment"
                                  },
                                  "type": "array"
                                }
                              },
                              "required": [
                                "segs"
                              ],
                              "type": "object"
                            }
                          },
                          "required": [
                            "outer",
                            "holes"
                          ],
                          "type": "object"
                        }
                      },
                      "required": [
                        "kind",
                        "region"
                      ],
                      "type": "object"
                    },
                    {
                      "additionalProperties": false,
                      "properties": {
                        "clip": {
                          "anyOf": [
                            {
                              "additionalProperties": false,
                              "properties": {
                                "rect": {
                                  "additionalProperties": false,
                                  "properties": {
                                    "max": {
                                      "items": {
                                        "type": "number"
                                      },
                                      "maxItems": 2,
                                      "minItems": 2,
                                      "type": "array"
                                    },
                                    "min": {
                                      "items": {
                                        "type": "number"
                                      },
                                      "maxItems": 2,
                                      "minItems": 2,
                                      "type": "array"
                                    }
                                  },
                                  "required": [
                                    "min",
                                    "max"
                                  ],
                                  "type": "object"
                                }
                              },
                              "required": [
                                "rect"
                              ],
                              "type": "object"
                            },
                            {
                              "additionalProperties": false,
                              "properties": {
                                "circle": {
                                  "additionalProperties": false,
                                  "properties": {
                                    "center": {
                                      "items": {
                                        "type": "number"
                                      },
                                      "maxItems": 2,
                                      "minItems": 2,
                                      "type": "array"
                                    },
                                    "radius": {
                                      "exclusiveMinimum": 0,
                                      "type": "number"
                                    }
                                  },
                                  "required": [
                                    "center",
                                    "radius"
                                  ],
                                  "type": "object"
                                }
                              },
                              "required": [
                                "circle"
                              ],
                              "type": "object"
                            }
                          ]
                        },
                        "kind": {
                          "const": "picture"
                        },
                        "opacity": {
                          "type": "number"
                        },
                        "rect": {
                          "additionalProperties": false,
                          "properties": {
                            "max": {
                              "items": {
                                "type": "number"
                              },
                              "maxItems": 2,
                              "minItems": 2,
                              "type": "array"
                            },
                            "min": {
                              "items": {
                                "type": "number"
                              },
                              "maxItems": 2,
                              "minItems": 2,
                              "type": "array"
                            }
                          },
                          "required": [
                            "min",
                            "max"
                          ],
                          "type": "object"
                        },
                        "source": {
                          "minimum": 0,
                          "type": "integer"
                        }
                      },
                      "required": [
                        "kind",
                        "source",
                        "rect",
                        "opacity"
                      ],
                      "type": "object"
                    },
                    {
                      "additionalProperties": false,
                      "properties": {
                        "angle": {
                          "type": "number"
                        },
                        "clusters": {
                          "items": {
                            "additionalProperties": false,
                            "properties": {
                              "glyphs": {
                                "additionalProperties": false,
                                "properties": {
                                  "end": {
                                    "minimum": 0,
                                    "type": "integer"
                                  },
                                  "start": {
                                    "minimum": 0,
                                    "type": "integer"
                                  }
                                },
                                "required": [
                                  "start",
                                  "end"
                                ],
                                "type": "object"
                              },
                              "text": {
                                "additionalProperties": false,
                                "properties": {
                                  "end": {
                                    "minimum": 0,
                                    "type": "integer"
                                  },
                                  "start": {
                                    "minimum": 0,
                                    "type": "integer"
                                  }
                                },
                                "required": [
                                  "start",
                                  "end"
                                ],
                                "type": "object"
                              }
                            },
                            "required": [
                              "glyphs",
                              "text"
                            ],
                            "type": "object"
                          },
                          "type": "array"
                        },
                        "font": {
                          "items": {
                            "maximum": 255,
                            "minimum": 0,
                            "type": "integer"
                          },
                          "maxItems": 32,
                          "minItems": 32,
                          "type": "array"
                        },
                        "glyphs": {
                          "items": {
                            "additionalProperties": false,
                            "properties": {
                              "advance": {
                                "type": "number"
                              },
                              "id": {
                                "minimum": 0,
                                "type": "integer"
                              },
                              "rise": {
                                "type": "number"
                              },
                              "x": {
                                "type": "number"
                              }
                            },
                            "required": [
                              "id",
                              "x",
                              "rise",
                              "advance"
                            ],
                            "type": "object"
                          },
                          "type": "array"
                        },
                        "kind": {
                          "const": "text"
                        },
                        "origin": {
                          "items": {
                            "type": "number"
                          },
                          "maxItems": 2,
                          "minItems": 2,
                          "type": "array"
                        },
                        "rtl": {
                          "type": "boolean"
                        },
                        "scale": {
                          "type": "number"
                        },
                        "slant": {
                          "type": "number"
                        },
                        "text": {
                          "type": "string"
                        }
                      },
                      "required": [
                        "kind",
                        "font",
                        "scale",
                        "origin",
                        "angle",
                        "slant",
                        "glyphs",
                        "text",
                        "clusters",
                        "rtl"
                      ],
                      "type": "object"
                    }
                  ]
                },
                "type": "array"
              },
              "kind": {
                "enum": [
                  "drawing_border",
                  "sheet_image",
                  "view",
                  "dimension",
                  "note",
                  "view_label",
                  "centre_mark",
                  "centre_line",
                  "balloon",
                  "parts_list",
                  "revision_table",
                  "fill",
                  "sketch",
                  "placed_symbol",
                  "revision_tag",
                  "title_block"
                ]
              },
              "object": {
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "object",
              "kind",
              "items"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "size_mm": {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "size_mm",
        "groups"
      ],
      "type": "object"
    },
    "SheetPaperSegment": {
      "anyOf": [
        {
          "$ref": "#/$defs/PaperSegment"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "p0": {
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "p1": {
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "p2": {
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "p3": {
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "type": {
              "const": "cubic"
            }
          },
          "required": [
            "type",
            "p0",
            "p1",
            "p2",
            "p3"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "a": {
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "apex": {
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "b": {
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "conic"
            },
            "w": {
              "exclusiveMinimum": 0,
              "type": "number"
            }
          },
          "required": [
            "type",
            "a",
            "apex",
            "b",
            "w"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "n": {
              "maximum": 9,
              "minimum": 4,
              "type": "integer"
            },
            "p": {
              "items": {
                "items": {
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "maxItems": 10,
              "minItems": 10,
              "type": "array"
            },
            "type": {
              "const": "bezier"
            }
          },
          "required": [
            "type",
            "n",
            "p"
          ],
          "type": "object"
        }
      ]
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
    "SheetSceneTag": {
      "description": "One revision tag on the sheet: whether it is in the scene, with why not, or why its text is left out.",
      "properties": {
        "drawn": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "tag": {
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
        "tag",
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.scene` returns.",
  "properties": {
    "annotation_failures": {
      "description": "Centre annotations omitted and why.",
      "items": {
        "$ref": "#/$defs/SheetAnnotationFailure"
      },
      "type": "array"
    },
    "auto_marks": {
      "description": "Each automatic centre mark and centre line drawn, in paint order.",
      "items": {
        "$ref": "#/$defs/SheetAutoMark"
      },
      "type": "array"
    },
    "balloons": {
      "description": "Each balloon of a view on the sheet, by view and id.",
      "items": {
        "$ref": "#/$defs/SheetSceneBalloon"
      },
      "type": "array"
    },
    "dimensions": {
      "description": "Each dimension of a view on the sheet, by view and id.",
      "items": {
        "$ref": "#/$defs/SheetSceneDimension"
      },
      "type": "array"
    },
    "fills": {
      "description": "Each authored fill, separately from the owning sketches and views.",
      "items": {
        "$ref": "#/$defs/SheetSceneFill"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "notes": {
      "description": "Each note of a view on the sheet, by view and id, then each note on the sheet, by id.",
      "items": {
        "$ref": "#/$defs/SheetSceneNote"
      },
      "type": "array"
    },
    "objects": {
      "description": "The sheet's border, then each view on it, then each dimension, note, balloon, table and sketch drawn, in paint order:\neach that is on paper. What draws nothing and has no boundary isn't one.",
      "items": {
        "$ref": "#/$defs/SheetObjectResult"
      },
      "type": "array"
    },
    "out_of_date": {
      "description": "The views, dimensions, notes, balloons and sketches a deferred drawing shows as they last were.",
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
    "scene": {
      "$ref": "#/$defs/SheetPaperScene"
    },
    "sheet": {
      "type": "string"
    },
    "sketches": {
      "description": "Each sheet sketch on the sheet, in id order.",
      "items": {
        "$ref": "#/$defs/SheetSceneSketch"
      },
      "type": "array"
    },
    "tables": {
      "description": "Each table on the sheet, by id.",
      "items": {
        "$ref": "#/$defs/SheetSceneTable"
      },
      "type": "array"
    },
    "tags": {
      "description": "Each revision tag on the sheet, in the drawing's order.",
      "items": {
        "$ref": "#/$defs/SheetSceneTag"
      },
      "type": "array"
    },
    "views": {
      "description": "Each view on the sheet, in id order.",
      "items": {
        "$ref": "#/$defs/SheetSceneView"
      },
      "type": "array"
    }
  },
  "required": [
    "sheet",
    "scene",
    "views",
    "objects",
    "dimensions",
    "tables",
    "sketches",
    "fills"
  ],
  "title": "SheetSceneResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sheet: id or name → {sheet, scene: {size_mm, groups: [{object, kind: drawing_border|sheet_image|view|dimension|note|balloon|centre_mark|centre_line|parts_list|revision_table|revision_tag|fill|sketch|placed_symbol|title_block, items: [{kind: stroke, path, closed, width_mm} or {kind: fill, region} or {kind: picture, source, rect: {min, max}, opacity} or {kind: text, font, scale, origin, angle, slant, glyphs, text, clusters, rtl}]}], fonts?: [the fonts its text names, by id, with their glyphs and never their bytes]} in paint order: the sheet's drawing border (object: the sheet), then each image on it by id (object and source: the placement), then each view on it by id (object: the view; its hidden lines dashed, under its visible ones), then the dimensions, notes and balloons of those views by view and id (object: the dimension, note or balloon; lines, arrowheads and text, set in the drawing's font and language, in paper millimetres at any scale; a note's fields read as its sheet's title block's do, its leader to where it points now; a balloon's circle round its number in its parts list, its leader to its edge's middle), then centre marks and lines (automatic marks use the view as their object), then its parts lists and revision tables by id (object: the table; its lines and its words, where its place puts it), then the notes on the sheet by id, then each sheet sketch by id, then each placed symbol by id (object: the placement; its lines, fills and text, set as a note's, from its view's centre when it is anchored to a view), then its title block's lines (object: the sheet), views: [{view, status: drawn|placeholder|failed, reason?, stats?}], objects: [{object, kind, bounds_mm: {min, max}, boundary_mm?}], where the border, each placed image, each view, each dimension, each note and each table sit on paper (what draws nothing and has no boundary isn't one), dimensions: [{dimension, view, status: ok|overridden|ambiguous|suppressed|lost|unmeasurable, drawn, why?}], notes?: [{note, view?: none on the sheet, status, drawn, why?}], balloons?: [{balloon, view, status, row_status: ok|no_list|not_found|reference|no_row|unread, item?, drawn, why?}], tables: [{table, status: ok|failed, drawn, why?}], annotation_failures?: [{object, view, kind, reason}], auto_marks?: [{view, line, reference, bounds_mm}], each automatic centre mark and centre line drawn with the rim that drawing.auto_center_mark.exclude takes as reference, sketches: [{sketch, status: drawn|empty|failed, reason?}]}. A table that can't be read or laid out says why, and the rest of the sheet still draws; one with a word the drawing's fonts can't set leaves that word off and says why. A view with nothing to measure, or one that can't be drawn yet, is left out and says why, and so is a dimension that isn't found again or whose view isn't drawn; one whose text the drawing's font can't set keeps its lines and says why. A note whose reference is lost keeps its text, with no leader, and a lost balloon keeps its circle and number; one with no row keeps an empty circle and says why. Read-only; a view of another configuration evaluates a copy of the design; the design is unchanged. A deferred drawing draws only what drawing.update allows; out_of_date lists the views, dimensions, notes, balloons and sketches it shows as they last were.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "export",
  "id": "drawing.scene",
  "label": "Draw Sheet",
  "panel": "",
  "params": "sheet: id or name → {sheet, scene: {size_mm, groups: [{object, kind: drawing_border|sheet_image|view|dimension|note|balloon|centre_mark|centre_line|parts_list|revision_table|revision_tag|fill|sketch|placed_symbol|title_block, items: [{kind: stroke, path, closed, width_mm} or {kind: fill, region} or {kind: picture, source, rect: {min, max}, opacity} or {kind: text, font, scale, origin, angle, slant, glyphs, text, clusters, rtl}]}], fonts?: [the fonts its text names, by id, with their glyphs and never their bytes]} in paint order: the sheet's drawing border (object: the sheet), then each image on it by id (object and source: the placement), then each view on it by id (object: the view; its hidden lines dashed, under its visible ones), then the dimensions, notes and balloons of those views by view and id (object: the dimension, note or balloon; lines, arrowheads and text, set in the drawing's font and language, in paper millimetres at any scale; a note's fields read as its sheet's title block's do, its leader to where it points now; a balloon's circle round its number in its parts list, its leader to its edge's middle), then centre marks and lines (automatic marks use the view as their object), then its parts lists and revision tables by id (object: the table; its lines and its words, where its place puts it), then the notes on the sheet by id, then each sheet sketch by id, then each placed symbol by id (object: the placement; its lines, fills and text, set as a note's, from its view's centre when it is anchored to a view), then its title block's lines (object: the sheet), views: [{view, status: drawn|placeholder|failed, reason?, stats?}], objects: [{object, kind, bounds_mm: {min, max}, boundary_mm?}], where the border, each placed image, each view, each dimension, each note and each table sit on paper (what draws nothing and has no boundary isn't one), dimensions: [{dimension, view, status: ok|overridden|ambiguous|suppressed|lost|unmeasurable, drawn, why?}], notes?: [{note, view?: none on the sheet, status, drawn, why?}], balloons?: [{balloon, view, status, row_status: ok|no_list|not_found|reference|no_row|unread, item?, drawn, why?}], tables: [{table, status: ok|failed, drawn, why?}], annotation_failures?: [{object, view, kind, reason}], auto_marks?: [{view, line, reference, bounds_mm}], each automatic centre mark and centre line drawn with the rim that drawing.auto_center_mark.exclude takes as reference, sketches: [{sketch, status: drawn|empty|failed, reason?}]}. A table that can't be read or laid out says why, and the rest of the sheet still draws; one with a word the drawing's fonts can't set leaves that word off and says why. A view with nothing to measure, or one that can't be drawn yet, is left out and says why, and so is a dimension that isn't found again or whose view isn't drawn; one whose text the drawing's font can't set keeps its lines and says why. A note whose reference is lost keeps its text, with no leader, and a lost balloon keeps its circle and number; one with no row keeps an empty circle and says why. Read-only; a view of another configuration evaluates a copy of the design; the design is unchanged. A deferred drawing draws only what drawing.update allows; out_of_date lists the views, dimensions, notes, balloons and sketches it shows as they last were.",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | metadata changed | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
