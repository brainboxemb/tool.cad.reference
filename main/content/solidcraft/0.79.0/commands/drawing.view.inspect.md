{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.inspect",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.view.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.view.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.view.inspect.json)

## Input JSON Schema

What \`drawing.view.inspect\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` view ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes | An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms. |  |


### Referenced types

#### Input JSON Schema type DrawingViewId

` string `

An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingViewId": {
      "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.view.inspect` takes.",
  "properties": {
    "view": {
      "$ref": "#/$defs/DrawingViewId",
      "description": "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms."
    }
  },
  "required": [
    "view"
  ],
  "title": "InspectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.view.inspect\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` balloons ` | ` array ` of (` string `) | Yes | Its balloons' ids, in id order. |  |
| ` bodies ` | ` array ` of ([` ViewBodyResult `](#output-json-schema-type-viewbodyresult)) | Yes | Every body its design places, in the order the design places them, before its source, \`hide\` and \`hide\_bodies\` leave any out, each by the key \`hide\_bodies\` names it by, with whether it draws it now. Empty when the design places nothing it can read (\`extents.provenance\` says why). |  |
| ` boundary_mm ` | [` BoxResult `](#output-json-schema-type-boxresult) | Yes | Where it sits on its sheet: its extents grown by \`reference\_shown\_percent\`, at its scale, with the model's middle on its centre; a placeholder 20 mm each way when there's nothing to measure. |  |
| ` choices ` | [` ChoicesResult `](#output-json-schema-type-choicesresult) | Yes |  |  |
| ` dimensions ` | ` array ` of (` string `) | Yes | Its dimensions' ids, in id order. |  |
| ` direction ` | [` ViewResult `](#output-json-schema-type-viewresult) | Yes | Which way it looks, as resolved through its parents. |  |
| ` extents ` | [` ExtentsResult `](#output-json-schema-type-extentsresult) | Yes | The extents on its plane of what it shows. |  |
| ` kind ` | ` string ` | Yes | \`base\`, \`projected\`, \`section\`, \`pictorial\`, \`auxiliary\` or \`flat\`. |  |
| ` place ` | [` PlaceParam `](#output-json-schema-type-placeparam) | Yes |  |  |
| ` reference_shown_percent ` | ` number ` | Yes |  | format: ` "double" ` |
| ` rotation ` | ` number ` | Yes | How far it is turned on its sheet about its centre, in degrees anticlockwise: 0 unturned. | format: ` "double" ` |
| ` settings ` | [` SettingsResult `](#output-json-schema-type-settingsresult) | Yes |  |  |
| ` sheet ` | ` string ` | Yes |  |  |
| ` source ` | ` string ` | Yes | The design it draws: its own source, or its base view's. |  |
| ` view ` | ` string ` | Yes |  |  |
| ` axonometry ` | [` Axonometry `](#output-json-schema-type-axonometry) \| ` null ` | No | A pictorial view's axonometry. |  |
| ` border ` | ` boolean \| null ` | No | Whether a detail view draws its region's outline round itself. |  |
| ` boundary ` | [` DetailBoundaryResult `](#output-json-schema-type-detailboundaryresult) \| ` null ` | No | A detail view's region on its parent's plane, in model millimetres. |  |
| ` breaks ` | [` SavedBreaks `](#output-json-schema-type-savedbreaks) \| ` null ` | No |  |  |
| ` centre_circles ` | ` array ` of (` string `) | No | Its pitch circles, in id order; absent when there are none. |  |
| ` centre_lines ` | ` array ` of (` string `) | No | Its manual centre lines, in id order; absent when there are none. |  |
| ` centre_marks ` | ` array ` of (` string `) | No | Its manual centre marks, in id order; absent when there are none. |  |
| ` cut_only ` | [` CutOnly `](#output-json-schema-type-cutonly) \| ` null ` | No | For a section view that shows only its cut faces, where it puts them: \`revolved\` or \`removed\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` hatch_thin_faces ` | ` boolean \| null ` | No | Whether thin faces are hatched, for section views that offer the choice. |  |
| ` label ` | [` LabelResult `](#output-json-schema-type-labelresult) \| ` null ` | No | Its label, when it has one. |  |
| ` linked ` | ` not specified ` | No | A projected or pictorial view's display settings: \`true\` when all follow its parent, \`false\` when none does, \`"partly"\` otherwise. None for a base view. |  |
| ` name ` | ` string \| null ` | No | What the person named it, when they have. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` parent ` | ` string \| null ` | No |  |  |
| ` side ` | ` string \| null ` | No | The side of its parent a projected view sits on, or the diagonal a pictorial view sits on. |  |
| ` toward ` | ` array \| null ` | No | The side of its parent an auxiliary view sits on: a unit \`\[dx, dy\]\` on the parent's paper. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` unmatched ` | ` array ` of ([` HiddenBodyParam `](#output-json-schema-type-hiddenbodyparam)) | No | The entries of its \`hide\_bodies\` that name no body its design places there: a body renamed or deleted since, which the view draws again if it comes back under its old name. Left out when every entry matches. |  |


### Structure: ` axonometry `

- ` anyOf 1 ` — [` Axonometry `](#output-json-schema-type-axonometry)
- ` anyOf 2 ` — ` null `

### Structure: ` balloons `

- ` Array item ` — ` string `

### Structure: ` bodies `

- ` Array item ` — [` ViewBodyResult `](#output-json-schema-type-viewbodyresult)

### Structure: ` boundary `

- ` anyOf 1 ` — [` DetailBoundaryResult `](#output-json-schema-type-detailboundaryresult)
- ` anyOf 2 ` — ` null `

### Structure: ` breaks `

- ` anyOf 1 ` — [` SavedBreaks `](#output-json-schema-type-savedbreaks)
- ` anyOf 2 ` — ` null `

### Structure: ` centre_circles `

- ` Array item ` — ` string `

### Structure: ` centre_lines `

- ` Array item ` — ` string `

### Structure: ` centre_marks `

- ` Array item ` — ` string `

### Structure: ` cut_only `

- ` anyOf 1 ` — [` CutOnly `](#output-json-schema-type-cutonly)
- ` anyOf 2 ` — ` null `

### Structure: ` dimensions `

- ` Array item ` — ` string `

### Structure: ` label `

- ` anyOf 1 ` — [` LabelResult `](#output-json-schema-type-labelresult)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` toward `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` unmatched `

- ` Array item ` — [` HiddenBodyParam `](#output-json-schema-type-hiddenbodyparam)

### Referenced types

#### Output JSON Schema type Axonometry

` string ` \| ` object `

A pictorial view's axonometry: isometric (the default: its parent's paper x, paper y and depth at one scale), dimetric (ISO 5456-3's: the depth at half, for a view of main importance), or \{scales: \[x, y, depth\]\}, any three scales in proportion (a trimetric view's; each squared at most the other two squared together).

- ` oneOf 1 ` — ` string `: enum: ` ["isometric", "dimetric"] `
- ` oneOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` scales ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: exclusiveMinimum: ` 0 `

#### Output JSON Schema type BoxResult

` object `

A box on the sheet, in paper millimetres.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BreakBand

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` end ` | ` number ` | Yes |  | format: ` "double" ` |
| ` gap_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` start ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ChoicesResult

` object `

The values a window offers for a view's settings.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` scale ` | ` array ` of (` string `) | Yes | The preset scales, largest first: ISO 5455's, with 1.5:1, 1:3, 1:4, 1:6 and 1:8. |  |
| ` visual_style ` | ` array ` of (` string `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ConfigurationResult

` object `

A view's configuration as inspect shows it: the setting, and what it draws.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drawn ` | [` DrawnRowResult `](#output-json-schema-type-drawnrowresult) \| ` null ` | Yes | The row it draws: the one it names, or for \`"active"\` the design's active row while the design matches it. Null when it draws none: the row is no longer in the design or can't be applied to it, or the design matches none of its rows. |  |
| ` from ` | [` FromResult `](#output-json-schema-type-fromresult) | Yes |  |  |
| ` set ` | ` any ` | Yes |  |  |
| ` value ` | ` any ` | Yes |  |  |
| ` errors ` | ` array ` of (` string `) | No | The features its row, or its thread symbols, fail to build that the design builds, each as \`name: error\`, as \`config.activate\` lists them. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` parent ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type CutOnly

` string `

Where a section that shows its cut faces alone puts them: turned into its parent view at the cutting line, or at a place of its own. enum: ` ["revolved", "removed"] `


#### Output JSON Schema type DetailBoundaryResult

` object ` \| ` object `

A detail's region as \`drawing.view.inspect\` reports it, in the form \`boundary\` takes.

- ` oneOf 1 ` — ` object `
    - ` circle ` — ` object ` (required in this object)
        - ` centre ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: format: ` "double" `
        - ` radius ` — ` number ` (required in this object): format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` rectangle ` — ` object ` (required in this object)
        - ` max ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: format: ` "double" `
        - ` min ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: format: ` "double" `

#### Output JSON Schema type DrawnJointResult

` object `

One joint as a view in a position of its own draws it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` values ` | ` array ` of (` number `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type DrawnRowResult

` object `

A row of the design's configuration table as a view draws it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ExtentsResult

` object `

A view's extents on its own plane, in model millimetres.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error_mm ` | ` number ` | Yes | How far the display mesh may lie inside a curved face: the largest display tolerance. For cut faces, how far a free-form edge may lie outside the box. | format: ` "double" ` |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` provenance ` | ` string ` | Yes | \`display\_mesh\`, \`flat\_pattern\` or \`cut\_faces\`; with a placeholder, why: \`past\_walk\_limit\`, \`no\_bodies\`, \`not\_placed\`, \`nothing\_chosen\`, \`no\_flat\`, \`cut\_away\`, \`not\_cut\`, \`no\_cut\_faces\` or \`tessellation\_failed\`. |  |
| ` status ` | ` string ` | Yes | \`approximate\`: measured on the display mesh, or on cut faces with a free-form edge; \`exact\`: a flat pattern view's flat, or cut faces; \`placeholder\`: nothing to measure, so the box is the placeholder's. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FromResult

` string ` \| ` "sheet" ` \| ` "drawing" `

Where a setting's value comes from.

- ` oneOf 1 ` — ` string `: enum: ` ["this", "parent", "default"] `
- ` oneOf 2 ` — ` "sheet" `: No view of the chain sets it: the view's sheet does.
- ` oneOf 3 ` — ` "drawing" `: No view of the chain nor its sheet sets it: the drawing does.

#### Output JSON Schema type HiddenBodyParam

` object `

One body of a part a view leaves out (#22107): the occurrences that place it, from the design's root (\`\[\]\`, the default, for the design's own bodies), and its definition's body name, as \`drawing.view.inspect\` lists the bodies a view draws.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` path ` | ` array ` of (` integer `) | Yes |  | default: ` [] ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LabelResult

` object `

A view's label as inspect answers it (#13044).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` letter ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` needed ` | ` boolean ` | Yes | Whether the view needs its label: it is placed apart from its projection place. |  |
| ` scale_words ` | ` string ` | Yes | The words before its scale, printed the same way. |  |
| ` show_letter ` | ` boolean ` | Yes |  |  |
| ` show_scale ` | ` boolean ` | Yes |  |  |
| ` shown ` | ` boolean ` | Yes |  |  |
| ` text ` | ` string \| null ` | Yes | What it reads on the sheet, a line for each part shown; null when it isn't drawn. |  |
| ` words ` | ` string ` | Yes | The words before its letter as the sheet prints them: built-in words in the drawing's language. |  |
| ` box_mm ` | [` BoxResult `](#output-json-schema-type-boxresult) \| ` null ` | No | The box round it on the sheet, when it is drawn and its text is set. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` offset ` | ` array \| null ` | No | From the view's centre; none: above the view. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` show_cutting_line ` | ` boolean \| null ` | No | Whether its cutting line is drawn on its parent; left out for a view that isn't a section. |  |


#### Output JSON Schema type OverlaysResult

` object `

A view's overlays as inspect shows them (#13048): the setting, and what each draws, in its order.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drawn ` | ` array ` of ([` PositionResult `](#output-json-schema-type-positionresult)) | Yes |  |  |
| ` from ` | [` FromResult `](#output-json-schema-type-fromresult) | Yes |  |  |
| ` set ` | ` any ` | Yes |  |  |
| ` value ` | ` any ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` parent ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type PlaceParam

` object ` \| ` object `

Where a saved view's centre sits on its sheet, in paper millimetres.

- ` oneOf 1 ` — ` object `: At this point of the sheet, from its lower-left corner.
    - ` at ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 2 ` — ` object `: Lined up with its parent, this far along the free axis (a projected view only).
    - ` aligned ` — ` number ` (required in this object): format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.

#### Output JSON Schema type PoseResult

` object `

A view's position as inspect shows it: the setting, and for a position of its own what it draws.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | [` FromResult `](#output-json-schema-type-fromresult) | Yes |  |  |
| ` set ` | ` any ` | Yes |  |  |
| ` value ` | ` any ` | Yes |  |  |
| ` drawn ` | ` array \| null ` | No | The joints it draws, at the values they take once driven (a value past a limit draws at the limit), in degrees and mm. Empty when the joints can't be driven. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` parent ` | ` string \| null ` | No |  |  |
| ` skipped ` | ` array \| null ` | No | The ids of the joints it names that the design no longer has. |  |
| ` study ` | [` StudyStepResult `](#output-json-schema-type-studystepresult) \| ` null ` | No | The motion study step it draws, for a step of a study the design has: a saved step past the study's end draws its last. |  |


#### Output JSON Schema type PositionResult

` object `

What a position of a view's assembly draws, for one other than the design's own placement.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drawn ` | ` array \| null ` | No | The joints it draws, at the values they take once driven (a value past a limit draws at the limit), in degrees and mm. Empty when the joints can't be driven. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` skipped ` | ` array \| null ` | No | The ids of the joints it names that the design no longer has. |  |
| ` study ` | [` StudyStepResult `](#output-json-schema-type-studystepresult) \| ` null ` | No | The motion study step it draws, for a step of a study the design has: a saved step past the study's end draws its last. |  |


#### Output JSON Schema type SavedBreaks

` object `

The breaks a saved view owns, in the same coordinates as the editing command.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_rad ` | ` number ` | Yes |  | format: ` "double" ` |
| ` breaks ` | ` array ` of ([` BreakBand `](#output-json-schema-type-breakband)) | Yes |  |  |
| ` shortening_axis ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SettingResult

` object `

One of a saved view's settings: its value, where it comes from (the parent's id when it is a parent), and what the view sets itself (null when it follows).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | [` FromResult `](#output-json-schema-type-fromresult) | Yes |  |  |
| ` set ` | ` string \| null ` | Yes |  |  |
| ` value ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` parent ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type SettingResult2

` object `

One of a saved view's settings: its value, where it comes from (the parent's id when it is a parent), and what the view sets itself (null when it follows).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | [` FromResult `](#output-json-schema-type-fromresult) | Yes |  |  |
| ` set ` | ` boolean \| null ` | Yes |  |  |
| ` value ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` parent ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type SettingResult3

` object `

One of a saved view's settings: its value, where it comes from (the parent's id when it is a parent), and what the view sets itself (null when it follows).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | [` FromResult `](#output-json-schema-type-fromresult) | Yes |  |  |
| ` set ` | ` array \| null ` | Yes |  |  |
| ` value ` | ` array \| null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` parent ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type SettingResult4

` object `

One of a saved view's settings: its value, where it comes from (the parent's id when it is a parent), and what the view sets itself (null when it follows).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | [` FromResult `](#output-json-schema-type-fromresult) | Yes |  |  |
| ` set ` | ` array \| null ` | Yes |  |  |
| ` value ` | ` array \| null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` parent ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type SettingResult5

` object `

One of a saved view's settings: its value, where it comes from (the parent's id when it is a parent), and what the view sets itself (null when it follows).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | [` FromResult `](#output-json-schema-type-fromresult) | Yes |  |  |
| ` set ` | ` any ` | Yes |  |  |
| ` value ` | ` any ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` parent ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type SettingsResult

` object `

A saved view's settings.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` configuration ` | [` ConfigurationResult `](#output-json-schema-type-configurationresult) | Yes | The configuration of the design it draws: \`"active"\`, or \`\{"row": id\}\` for a row of the design's configuration table. |  |
| ` exploded ` | [` SettingResult5 `](#output-json-schema-type-settingresult5) | Yes | The state of the assembly it draws: \`"assembled"\`, or \`\{"view": id\}\` for an exploded view. |  |
| ` hide ` | [` SettingResult3 `](#output-json-schema-type-settingresult3) | Yes | Occurrence paths it leaves out, with everything under them: none when null. |  |
| ` hide_bodies ` | [` SettingResult4 `](#output-json-schema-type-settingresult4) | Yes | Bodies of its parts it leaves out, each on its own: none when null. |  |
| ` line_group ` | [` SettingResult `](#output-json-schema-type-settingresult) | Yes | The ISO 128 line group it is drawn in, by its wide line. |  |
| ` occurrences ` | [` SettingResult3 `](#output-json-schema-type-settingresult3) | Yes | The occurrence subtrees it draws: every body when null. |  |
| ` overlays ` | [` OverlaysResult `](#output-json-schema-type-overlaysresult) | Yes | The other positions it draws over its own, in phantom lines: a list of positions as \`pose\` shows one. |  |
| ` pose ` | [` PoseResult `](#output-json-schema-type-poseresult) | Yes | The position of its assembly it draws: \`"designed"\`, \`\{"joints": \[...\]\}\` as saved (radians and mm), or \`\{"study": \{"id": .., "step": ..\}\}\`. |  |
| ` reference_hides_model ` | [` SettingResult2 `](#output-json-schema-type-settingresult2) | Yes |  |  |
| ` reference_style ` | [` SettingResult `](#output-json-schema-type-settingresult) | Yes |  |  |
| ` scale ` | [` SettingResult `](#output-json-schema-type-settingresult) | Yes |  |  |
| ` shows ` | [` SettingResult `](#output-json-schema-type-settingresult) | Yes | Which bodies it draws: \`all\`, or \`design\` for only those the design shows. |  |
| ` tangent_edges ` | [` SettingResult `](#output-json-schema-type-settingresult) | Yes |  |  |
| ` thread_symbols ` | [` SettingResult2 `](#output-json-schema-type-settingresult2) | Yes | Whether it draws the design's modeled threads as thread symbols. |  |
| ` visual_style ` | [` SettingResult `](#output-json-schema-type-settingresult) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StudyStepResult

` object `

A motion study's step as a view draws it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` step ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ViewBodyResult

` object `

One body a view's design places, as \`drawing.view.inspect\` lists it (#22107).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | Its definition's body name. |  |
| ` drawn ` | ` boolean ` | Yes | Whether the view draws it: false when its source doesn't choose it, a \`hide\` path covers it, or \`hide\_bodies\` names it. |  |
| ` path ` | ` array ` of (` integer `) | Yes | The occurrences that place it, from the design's root: \`\[\]\` for the design's own bodies. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ViewResult

` object `

The view's basis as resolved: its name when it has one, the line of sight and the paper axes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` direction ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` x ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` y ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` named ` | ` string \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Axonometry": {
      "description": "A pictorial view's axonometry: isometric (the default: its parent's paper x, paper y and depth at one scale), dimetric (ISO 5456-3's: the depth at half, for a view of main importance), or {scales: [x, y, depth]}, any three scales in proportion (a trimetric view's; each squared at most the other two squared together).",
      "oneOf": [
        {
          "enum": [
            "isometric",
            "dimetric"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "scales": {
              "items": {
                "exclusiveMinimum": 0,
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "scales"
          ],
          "type": "object"
        }
      ]
    },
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
    "BreakBand": {
      "additionalProperties": false,
      "properties": {
        "end": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap_mm": {
          "format": "double",
          "type": "number"
        },
        "start": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "start",
        "end",
        "gap_mm"
      ],
      "type": "object"
    },
    "ChoicesResult": {
      "description": "The values a window offers for a view's settings.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "scale": {
          "description": "The preset scales, largest first: ISO 5455's, with 1.5:1, 1:3, 1:4, 1:6 and 1:8.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "visual_style": {
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "visual_style",
        "scale"
      ],
      "type": "object"
    },
    "ConfigurationResult": {
      "description": "A view's configuration as inspect shows it: the setting, and what it draws.",
      "properties": {
        "drawn": {
          "anyOf": [
            {
              "$ref": "#/$defs/DrawnRowResult"
            },
            {
              "type": "null"
            }
          ],
          "description": "The row it draws: the one it names, or for `\"active\"` the design's active row while the design\nmatches it. Null when it draws none: the row is no longer in the design or can't be applied to\nit, or the design matches none of its rows."
        },
        "errors": {
          "description": "The features its row, or its thread symbols, fail to build that the design builds, each as `name: error`, as\n`config.activate` lists them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "$ref": "#/$defs/FromResult"
        },
        "parent": {
          "type": [
            "string",
            "null"
          ]
        },
        "set": true,
        "value": true
      },
      "required": [
        "value",
        "from",
        "set",
        "drawn"
      ],
      "type": "object"
    },
    "CutOnly": {
      "description": "Where a section that shows its cut faces alone puts them: turned into its parent view at the cutting line, or at a place of its own.",
      "enum": [
        "revolved",
        "removed"
      ],
      "type": "string"
    },
    "DetailBoundaryResult": {
      "description": "A detail's region as `drawing.view.inspect` reports it, in the form `boundary` takes.",
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "circle": {
              "properties": {
                "centre": {
                  "items": {
                    "format": "double",
                    "type": "number"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "radius": {
                  "format": "double",
                  "type": "number"
                }
              },
              "required": [
                "centre",
                "radius"
              ],
              "type": "object"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "circle"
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
            "rectangle": {
              "properties": {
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
            }
          },
          "required": [
            "rectangle"
          ],
          "type": "object"
        }
      ]
    },
    "DrawnJointResult": {
      "description": "One joint as a view in a position of its own draws it.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "values": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        }
      },
      "required": [
        "joint",
        "name",
        "values"
      ],
      "type": "object"
    },
    "DrawnRowResult": {
      "description": "A row of the design's configuration table as a view draws it.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    },
    "ExtentsResult": {
      "description": "A view's extents on its own plane, in model millimetres.",
      "properties": {
        "error_mm": {
          "description": "How far the display mesh may lie inside a curved face: the largest display tolerance. For cut\nfaces, how far a free-form edge may lie outside the box.",
          "format": "double",
          "type": "number"
        },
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
        },
        "provenance": {
          "description": "`display_mesh`, `flat_pattern` or `cut_faces`; with a placeholder, why: `past_walk_limit`,\n`no_bodies`, `not_placed`, `nothing_chosen`, `no_flat`, `cut_away`, `not_cut`, `no_cut_faces`\nor `tessellation_failed`.",
          "type": "string"
        },
        "status": {
          "description": "`approximate`: measured on the display mesh, or on cut faces with a free-form edge; `exact`: a\nflat pattern view's flat, or cut faces; `placeholder`: nothing to measure, so the box is the\nplaceholder's.",
          "type": "string"
        }
      },
      "required": [
        "min",
        "max",
        "error_mm",
        "status",
        "provenance"
      ],
      "type": "object"
    },
    "FromResult": {
      "description": "Where a setting's value comes from.",
      "oneOf": [
        {
          "enum": [
            "this",
            "parent",
            "default"
          ],
          "type": "string"
        },
        {
          "const": "sheet",
          "description": "No view of the chain sets it: the view's sheet does.",
          "type": "string"
        },
        {
          "const": "drawing",
          "description": "No view of the chain nor its sheet sets it: the drawing does.",
          "type": "string"
        }
      ]
    },
    "HiddenBodyParam": {
      "additionalProperties": false,
      "description": "One body of a part a view leaves out (#22107): the occurrences that place it, from the design's root\n(`[]`, the default, for the design's own bodies), and its definition's body name, as\n`drawing.view.inspect` lists the bodies a view draws.",
      "properties": {
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "default": [],
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "path",
        "body"
      ],
      "type": "object"
    },
    "LabelResult": {
      "description": "A view's label as inspect answers it (#13044).",
      "properties": {
        "box_mm": {
          "anyOf": [
            {
              "$ref": "#/$defs/BoxResult"
            },
            {
              "type": "null"
            }
          ],
          "description": "The box round it on the sheet, when it is drawn and its text is set."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "letter": {
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "needed": {
          "description": "Whether the view needs its label: it is placed apart from its projection place.",
          "type": "boolean"
        },
        "offset": {
          "description": "From the view's centre; none: above the view.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "scale_words": {
          "description": "The words before its scale, printed the same way.",
          "type": "string"
        },
        "show_cutting_line": {
          "description": "Whether its cutting line is drawn on its parent; left out for a view that isn't a section.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "show_letter": {
          "type": "boolean"
        },
        "show_scale": {
          "type": "boolean"
        },
        "shown": {
          "type": "boolean"
        },
        "text": {
          "description": "What it reads on the sheet, a line for each part shown; null when it isn't drawn.",
          "type": [
            "string",
            "null"
          ]
        },
        "words": {
          "description": "The words before its letter as the sheet prints them: built-in words in the drawing's language.",
          "type": "string"
        }
      },
      "required": [
        "letter",
        "words",
        "scale_words",
        "name",
        "show_letter",
        "show_scale",
        "shown",
        "needed",
        "text"
      ],
      "type": "object"
    },
    "OverlaysResult": {
      "description": "A view's overlays as inspect shows them (#13048): the setting, and what each draws, in its order.",
      "properties": {
        "drawn": {
          "items": {
            "$ref": "#/$defs/PositionResult"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "$ref": "#/$defs/FromResult"
        },
        "parent": {
          "type": [
            "string",
            "null"
          ]
        },
        "set": true,
        "value": true
      },
      "required": [
        "value",
        "from",
        "set",
        "drawn"
      ],
      "type": "object"
    },
    "PlaceParam": {
      "description": "Where a saved view's centre sits on its sheet, in paper millimetres.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "At this point of the sheet, from its lower-left corner.",
          "properties": {
            "at": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "at"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Lined up with its parent, this far along the free axis (a projected view only).",
          "properties": {
            "aligned": {
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "aligned"
          ],
          "type": "object"
        }
      ]
    },
    "PoseResult": {
      "description": "A view's position as inspect shows it: the setting, and for a position of its own what it draws.",
      "properties": {
        "drawn": {
          "description": "The joints it draws, at the values they take once driven (a value past a limit draws at the\nlimit), in degrees and mm. Empty when the joints can't be driven.",
          "items": {
            "$ref": "#/$defs/DrawnJointResult"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "$ref": "#/$defs/FromResult"
        },
        "parent": {
          "type": [
            "string",
            "null"
          ]
        },
        "set": true,
        "skipped": {
          "description": "The ids of the joints it names that the design no longer has.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "study": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyStepResult"
            },
            {
              "type": "null"
            }
          ],
          "description": "The motion study step it draws, for a step of a study the design has: a saved step past the\nstudy's end draws its last."
        },
        "value": true
      },
      "required": [
        "value",
        "from",
        "set"
      ],
      "type": "object"
    },
    "PositionResult": {
      "description": "What a position of a view's assembly draws, for one other than the design's own placement.",
      "properties": {
        "drawn": {
          "description": "The joints it draws, at the values they take once driven (a value past a limit draws at the\nlimit), in degrees and mm. Empty when the joints can't be driven.",
          "items": {
            "$ref": "#/$defs/DrawnJointResult"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "skipped": {
          "description": "The ids of the joints it names that the design no longer has.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "study": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyStepResult"
            },
            {
              "type": "null"
            }
          ],
          "description": "The motion study step it draws, for a step of a study the design has: a saved step past the\nstudy's end draws its last."
        }
      },
      "type": "object"
    },
    "SavedBreaks": {
      "description": "The breaks a saved view owns, in the same coordinates as the editing command.",
      "properties": {
        "angle_rad": {
          "format": "double",
          "type": "number"
        },
        "breaks": {
          "items": {
            "$ref": "#/$defs/BreakBand"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "shortening_axis": {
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
        "angle_rad",
        "shortening_axis",
        "breaks"
      ],
      "type": "object"
    },
    "SettingResult": {
      "description": "One of a saved view's settings: its value, where it comes from (the parent's id when it is a\nparent), and what the view sets itself (null when it follows).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "$ref": "#/$defs/FromResult"
        },
        "parent": {
          "type": [
            "string",
            "null"
          ]
        },
        "set": {
          "type": [
            "string",
            "null"
          ]
        },
        "value": {
          "type": "string"
        }
      },
      "required": [
        "value",
        "from",
        "set"
      ],
      "type": "object"
    },
    "SettingResult2": {
      "description": "One of a saved view's settings: its value, where it comes from (the parent's id when it is a\nparent), and what the view sets itself (null when it follows).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "$ref": "#/$defs/FromResult"
        },
        "parent": {
          "type": [
            "string",
            "null"
          ]
        },
        "set": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "value": {
          "type": "boolean"
        }
      },
      "required": [
        "value",
        "from",
        "set"
      ],
      "type": "object"
    },
    "SettingResult3": {
      "description": "One of a saved view's settings: its value, where it comes from (the parent's id when it is a\nparent), and what the view sets itself (null when it follows).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "$ref": "#/$defs/FromResult"
        },
        "parent": {
          "type": [
            "string",
            "null"
          ]
        },
        "set": {
          "items": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "value": {
          "items": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "value",
        "from",
        "set"
      ],
      "type": "object"
    },
    "SettingResult4": {
      "description": "One of a saved view's settings: its value, where it comes from (the parent's id when it is a\nparent), and what the view sets itself (null when it follows).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "$ref": "#/$defs/FromResult"
        },
        "parent": {
          "type": [
            "string",
            "null"
          ]
        },
        "set": {
          "items": {
            "$ref": "#/$defs/HiddenBodyParam"
          },
          "type": [
            "array",
            "null"
          ]
        },
        "value": {
          "items": {
            "$ref": "#/$defs/HiddenBodyParam"
          },
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "value",
        "from",
        "set"
      ],
      "type": "object"
    },
    "SettingResult5": {
      "description": "One of a saved view's settings: its value, where it comes from (the parent's id when it is a\nparent), and what the view sets itself (null when it follows).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "$ref": "#/$defs/FromResult"
        },
        "parent": {
          "type": [
            "string",
            "null"
          ]
        },
        "set": true,
        "value": true
      },
      "required": [
        "value",
        "from",
        "set"
      ],
      "type": "object"
    },
    "SettingsResult": {
      "description": "A saved view's settings.",
      "properties": {
        "configuration": {
          "$ref": "#/$defs/ConfigurationResult",
          "description": "The configuration of the design it draws: `\"active\"`, or `{\"row\": id}` for a row of the\ndesign's configuration table."
        },
        "exploded": {
          "$ref": "#/$defs/SettingResult5",
          "description": "The state of the assembly it draws: `\"assembled\"`, or `{\"view\": id}` for an exploded view."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hide": {
          "$ref": "#/$defs/SettingResult3",
          "description": "Occurrence paths it leaves out, with everything under them: none when null."
        },
        "hide_bodies": {
          "$ref": "#/$defs/SettingResult4",
          "description": "Bodies of its parts it leaves out, each on its own: none when null."
        },
        "line_group": {
          "$ref": "#/$defs/SettingResult",
          "description": "The ISO 128 line group it is drawn in, by its wide line."
        },
        "occurrences": {
          "$ref": "#/$defs/SettingResult3",
          "description": "The occurrence subtrees it draws: every body when null."
        },
        "overlays": {
          "$ref": "#/$defs/OverlaysResult",
          "description": "The other positions it draws over its own, in phantom lines: a list of positions as `pose`\nshows one."
        },
        "pose": {
          "$ref": "#/$defs/PoseResult",
          "description": "The position of its assembly it draws: `\"designed\"`, `{\"joints\": [...]}` as saved (radians\nand mm), or `{\"study\": {\"id\": .., \"step\": ..}}`."
        },
        "reference_hides_model": {
          "$ref": "#/$defs/SettingResult2"
        },
        "reference_style": {
          "$ref": "#/$defs/SettingResult"
        },
        "scale": {
          "$ref": "#/$defs/SettingResult"
        },
        "shows": {
          "$ref": "#/$defs/SettingResult",
          "description": "Which bodies it draws: `all`, or `design` for only those the design shows."
        },
        "tangent_edges": {
          "$ref": "#/$defs/SettingResult"
        },
        "thread_symbols": {
          "$ref": "#/$defs/SettingResult2",
          "description": "Whether it draws the design's modeled threads as thread symbols."
        },
        "visual_style": {
          "$ref": "#/$defs/SettingResult"
        }
      },
      "required": [
        "scale",
        "visual_style",
        "reference_style",
        "reference_hides_model",
        "tangent_edges",
        "line_group",
        "occurrences",
        "hide",
        "hide_bodies",
        "shows",
        "exploded",
        "pose",
        "overlays",
        "configuration",
        "thread_symbols"
      ],
      "type": "object"
    },
    "StudyStepResult": {
      "description": "A motion study's step as a view draws it.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "step": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "id",
        "name",
        "step"
      ],
      "type": "object"
    },
    "ViewBodyResult": {
      "description": "One body a view's design places, as `drawing.view.inspect` lists it (#22107).",
      "properties": {
        "body": {
          "description": "Its definition's body name.",
          "type": "string"
        },
        "drawn": {
          "description": "Whether the view draws it: false when its source doesn't choose it, a `hide` path covers it,\nor `hide_bodies` names it.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "path": {
          "description": "The occurrences that place it, from the design's root: `[]` for the design's own bodies.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "path",
        "body",
        "drawn"
      ],
      "type": "object"
    },
    "ViewResult": {
      "description": "The view's basis as resolved: its name when it has one, the line of sight and the paper axes.",
      "properties": {
        "direction": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "named": {
          "type": [
            "string",
            "null"
          ]
        },
        "origin": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "x": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "y": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "direction",
        "x",
        "y",
        "origin"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.view.inspect` returns.",
  "properties": {
    "axonometry": {
      "anyOf": [
        {
          "$ref": "#/$defs/Axonometry"
        },
        {
          "type": "null"
        }
      ],
      "description": "A pictorial view's axonometry."
    },
    "balloons": {
      "description": "Its balloons' ids, in id order.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "bodies": {
      "description": "Every body its design places, in the order the design places them, before its source, `hide` and\n`hide_bodies` leave any out, each by the key `hide_bodies` names it by, with whether it draws it\nnow. Empty when the design places nothing it can read (`extents.provenance` says why).",
      "items": {
        "$ref": "#/$defs/ViewBodyResult"
      },
      "type": "array"
    },
    "border": {
      "description": "Whether a detail view draws its region's outline round itself.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "boundary": {
      "anyOf": [
        {
          "$ref": "#/$defs/DetailBoundaryResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "A detail view's region on its parent's plane, in model millimetres."
    },
    "boundary_mm": {
      "$ref": "#/$defs/BoxResult",
      "description": "Where it sits on its sheet: its extents grown by `reference_shown_percent`, at its scale,\nwith the model's middle on its centre; a placeholder 20 mm each way when there's nothing to measure."
    },
    "breaks": {
      "anyOf": [
        {
          "$ref": "#/$defs/SavedBreaks"
        },
        {
          "type": "null"
        }
      ]
    },
    "centre_circles": {
      "description": "Its pitch circles, in id order; absent when there are none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "centre_lines": {
      "description": "Its manual centre lines, in id order; absent when there are none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "centre_marks": {
      "description": "Its manual centre marks, in id order; absent when there are none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "choices": {
      "$ref": "#/$defs/ChoicesResult"
    },
    "cut_only": {
      "anyOf": [
        {
          "$ref": "#/$defs/CutOnly"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a section view that shows only its cut faces, where it puts them: `revolved` or `removed`."
    },
    "dimensions": {
      "description": "Its dimensions' ids, in id order.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "direction": {
      "$ref": "#/$defs/ViewResult",
      "description": "Which way it looks, as resolved through its parents."
    },
    "extents": {
      "$ref": "#/$defs/ExtentsResult",
      "description": "The extents on its plane of what it shows."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "hatch_thin_faces": {
      "description": "Whether thin faces are hatched, for section views that offer the choice.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "kind": {
      "description": "`base`, `projected`, `section`, `pictorial`, `auxiliary` or `flat`.",
      "type": "string"
    },
    "label": {
      "anyOf": [
        {
          "$ref": "#/$defs/LabelResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "Its label, when it has one."
    },
    "linked": {
      "description": "A projected or pictorial view's display settings: `true` when all follow its parent, `false`\nwhen none does, `\"partly\"` otherwise. None for a base view."
    },
    "name": {
      "description": "What the person named it, when they have.",
      "type": [
        "string",
        "null"
      ]
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "parent": {
      "type": [
        "string",
        "null"
      ]
    },
    "place": {
      "$ref": "#/$defs/PlaceParam"
    },
    "reference_shown_percent": {
      "format": "double",
      "type": "number"
    },
    "rotation": {
      "description": "How far it is turned on its sheet about its centre, in degrees anticlockwise: 0 unturned.",
      "format": "double",
      "type": "number"
    },
    "settings": {
      "$ref": "#/$defs/SettingsResult"
    },
    "sheet": {
      "type": "string"
    },
    "side": {
      "description": "The side of its parent a projected view sits on, or the diagonal a pictorial view sits on.",
      "type": [
        "string",
        "null"
      ]
    },
    "source": {
      "description": "The design it draws: its own source, or its base view's.",
      "type": "string"
    },
    "toward": {
      "description": "The side of its parent an auxiliary view sits on: a unit `[dx, dy]` on the parent's paper.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
        "null"
      ]
    },
    "unmatched": {
      "description": "The entries of its `hide_bodies` that name no body its design places there: a body renamed or\ndeleted since, which the view draws again if it comes back under its old name. Left out when\nevery entry matches.",
      "items": {
        "$ref": "#/$defs/HiddenBodyParam"
      },
      "type": "array"
    },
    "view": {
      "type": "string"
    }
  },
  "required": [
    "view",
    "sheet",
    "kind",
    "source",
    "direction",
    "place",
    "settings",
    "bodies",
    "reference_shown_percent",
    "rotation",
    "boundary_mm",
    "extents",
    "dimensions",
    "balloons",
    "choices"
  ],
  "title": "InspectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority) → {view, sheet, kind: base|projected|flat, source, parent?, side?, axonometry? (a pictorial view's), boundary? and border? (a detail view's region on its parent's plane, and whether it draws the region's outline round itself), direction, place: {at: [x, y]} or {aligned: n}, settings: {scale, visual_style, reference_style, reference_hides_model, tangent_edges, occurrences (null: every body), exploded ("assembled" or {view: id}), pose ("designed", {joints: [...]} as saved, in radians and mm, or {study: {id, step}}; with drawn?, skipped? and study? for a position of its own), overlays (the other positions it draws over its own in phantom lines: a list of positions as pose shows one, with drawn: what each draws), configuration ("active" or {row: id}, with drawn: {id, name} or null, and errors?), thread_symbols (whether it draws modeled threads as symbols), hide: {value, from: this|parent|default, parent?, set}, hide_bodies: as hide, [{path, body}] or null, shows: as hide, all|design}, unmatched?: [the hide_bodies entries that name no body the design places there now, as {path, body}: renamed or deleted since], bodies: [{path, body, drawn}: every body its design places, before source, hide and hide_bodies, and whether the view draws it now (false for one the design hides when shows: design)], reference_shown_percent, boundary_mm: {min, max} on the sheet (a 20 x 20 mm placeholder round the view's centre when there's nothing to measure), extents: {min, max, error_mm, status: approximate|exact (a flat pattern view's, and cut faces)|placeholder, provenance (a placeholder's reason: past_walk_limit, no_bodies, not_placed, nothing_chosen, no_exploded_view, not_posed, no_configuration, not_configured, no_flat, cut_away, not_cut, no_cut_faces or tessellation_failed; a flat pattern view's: flat_pattern; a section's of its cut faces alone: cut_faces)} in model mm on the view's plane, linked? (a projected view's display settings: true, false or "partly"), dimensions: [its dimensions' ids, in id order], balloons: [its balloons' ids, in id order], centre_marks: [its manual marks' ids], centre_lines: [its manual lines' ids], centre_circles: [its pitch circles' ids], choices: {visual_style, scale}}. Read-only; a view of another configuration or with thread symbols evaluates a copy of the design; the design is unchanged. A section view (kind: section) also reports hatch_thin_faces unless it is an offset section, and cut_only (revolved|removed) when it shows its cut faces alone.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.view.inspect",
  "label": "Inspect Drawing View",
  "panel": "",
  "params": "view: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority) → {view, sheet, kind: base|projected|flat, source, parent?, side?, axonometry? (a pictorial view's), boundary? and border? (a detail view's region on its parent's plane, and whether it draws the region's outline round itself), direction, place: {at: [x, y]} or {aligned: n}, settings: {scale, visual_style, reference_style, reference_hides_model, tangent_edges, occurrences (null: every body), exploded (\"assembled\" or {view: id}), pose (\"designed\", {joints: [...]} as saved, in radians and mm, or {study: {id, step}}; with drawn?, skipped? and study? for a position of its own), overlays (the other positions it draws over its own in phantom lines: a list of positions as pose shows one, with drawn: what each draws), configuration (\"active\" or {row: id}, with drawn: {id, name} or null, and errors?), thread_symbols (whether it draws modeled threads as symbols), hide: {value, from: this|parent|default, parent?, set}, hide_bodies: as hide, [{path, body}] or null, shows: as hide, all|design}, unmatched?: [the hide_bodies entries that name no body the design places there now, as {path, body}: renamed or deleted since], bodies: [{path, body, drawn}: every body its design places, before source, hide and hide_bodies, and whether the view draws it now (false for one the design hides when shows: design)], reference_shown_percent, boundary_mm: {min, max} on the sheet (a 20 x 20 mm placeholder round the view's centre when there's nothing to measure), extents: {min, max, error_mm, status: approximate|exact (a flat pattern view's, and cut faces)|placeholder, provenance (a placeholder's reason: past_walk_limit, no_bodies, not_placed, nothing_chosen, no_exploded_view, not_posed, no_configuration, not_configured, no_flat, cut_away, not_cut, no_cut_faces or tessellation_failed; a flat pattern view's: flat_pattern; a section's of its cut faces alone: cut_faces)} in model mm on the view's plane, linked? (a projected view's display settings: true, false or \"partly\"), dimensions: [its dimensions' ids, in id order], balloons: [its balloons' ids, in id order], centre_marks: [its manual marks' ids], centre_lines: [its manual lines' ids], centre_circles: [its pitch circles' ids], choices: {visual_style, scale}}. Read-only; a view of another configuration or with thread symbols evaluates a copy of the design; the design is unchanged. A section view (kind: section) also reports hatch_thin_faces unless it is an offset section, and cut_only (revolved|removed) when it shows its cut faces alone.",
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
| 0.79.0 (current) | metadata changed | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | metadata changed | output: modified |
| 0.75.0 | unchanged | output: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | output: modified |
| 0.52.0 | metadata changed | output: modified |
| 0.50.0 | metadata changed | output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
