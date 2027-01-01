{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.break",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.view.break.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.view.break.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.view.break.json)

## Input JSON Schema

Replace the parallel breaks on one saved view. An empty list clears them.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_rad ` | ` number ` | Yes | Direction of the cut lines, counterclockwise in the original view plane. | format: ` "double" ` |
| ` breaks ` | ` array ` of ([` BreakBand `](#input-json-schema-type-breakband)) | Yes | Positions in model mm along the cut normal. Each gap is measured on paper. | maxItems: ` 64 ` |
| ` view ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes | An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms. |  |
| ` shortening_axis ` | ` array ` of (` number `) | No |  | default: ` [1.0, 0.0] `; minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` breaks `

- ` Array item ` — [` BreakBand `](#input-json-schema-type-breakband)

### Structure: ` shortening_axis `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Input JSON Schema type BreakBand

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` end ` | ` number ` | Yes |  | format: ` "double" ` |
| ` gap_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` start ` | ` number ` | Yes |  | format: ` "double" ` |


#### Input JSON Schema type DrawingViewId

` string `

An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "BreakBand": {
      "additionalProperties": false,
      "properties": {
        "end": {
          "format": "double",
          "type": "number"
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
    "DrawingViewId": {
      "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Replace the parallel breaks on one saved view. An empty list clears them.",
  "properties": {
    "angle_rad": {
      "description": "Direction of the cut lines, counterclockwise in the original view plane.",
      "format": "double",
      "type": "number"
    },
    "breaks": {
      "description": "Positions in model mm along the cut normal. Each gap is measured on paper.",
      "items": {
        "$ref": "#/$defs/BreakBand"
      },
      "maxItems": 64,
      "type": "array"
    },
    "shortening_axis": {
      "default": [
        1.0,
        0.0
      ],
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "view": {
      "$ref": "#/$defs/DrawingViewId",
      "description": "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms."
    }
  },
  "required": [
    "view",
    "angle_rad",
    "breaks"
  ],
  "title": "ViewBreakParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` shortening_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` view ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "count": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "shortening_mm": {
      "format": "double",
      "type": "number"
    },
    "view": {
      "type": "string"
    }
  },
  "required": [
    "view",
    "count",
    "shortening_mm"
  ],
  "title": "ViewBreakResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority), angle_rad, shortening_axis?: [x,y], breaks: [{start,end,gap_mm}] → {view,count,shortening_mm}. Replace the view's parallel breaks in one undo step. Coordinates along the cut normal are in model mm. Gaps are in paper mm. Pass an empty list to clear the breaks.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "drawing_view_break",
  "id": "drawing.view.break",
  "label": "Break View",
  "panel": "VIEWS",
  "params": "view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority), angle_rad, shortening_axis?: [x,y], breaks: [{start,end,gap_mm}] → {view,count,shortening_mm}. Replace the view's parallel breaks in one undo step. Coordinates along the cut normal are in model mm. Gaps are in paper mm. Pass an empty list to clear the breaks.",
  "ribbon": [
    {
      "group": "Views",
      "in_menu": false,
      "label": "Break View",
      "tab": "Layout"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "DRAWING LAYOUT"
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
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | metadata changed | input: introduced, output: introduced |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | unchanged |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
