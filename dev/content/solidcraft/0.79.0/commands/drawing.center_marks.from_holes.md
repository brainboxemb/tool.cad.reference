{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.center_marks.from_holes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.center_marks.from_holes.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.center_marks.from_holes.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.center_marks.from_holes.json)

Add Center Marks from Holes

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` holes ` | ` array ` of ([` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge)) | Yes | Each hole's circular rim edge: three or more for a pitch circle, one or more for the centre marks the holes make. |  |
| ` overshoot_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` view ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes | An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms. |  |
| ` from_centre ` | ` boolean ` | No | Start a pitch circle's radial centre lines at the circle's centre, out through each hole, instead of drawing them across the holes alone. One or two holes make no such lines. | default: ` false ` |


### Structure: ` holes `

- ` Array item ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge)

### Referenced types

#### Input JSON Schema type DrawingDimensionEdge

` array ` of (` number `) \| ` object `

An edge: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingViewId

` string `

An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingDimensionEdge": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "object"
        }
      ],
      "description": "An edge: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top."
    },
    "DrawingViewId": {
      "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "from_centre": {
      "default": false,
      "description": "Start a pitch circle's radial centre lines at the circle's centre, out through each hole,\ninstead of drawing them across the holes alone. One or two holes make no such lines.",
      "type": "boolean"
    },
    "holes": {
      "description": "Each hole's circular rim edge: three or more for a pitch circle, one or more for the\ncentre marks the holes make.",
      "items": {
        "$ref": "#/$defs/DrawingDimensionEdge"
      },
      "type": "array"
    },
    "overshoot_mm": {
      "format": "double",
      "type": "number"
    },
    "view": {
      "$ref": "#/$defs/DrawingViewId",
      "description": "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms."
    }
  },
  "required": [
    "view",
    "holes",
    "overshoot_mm"
  ],
  "title": "AddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.center\_marks.from\_holes\` made from the picked holes, and the new records' ids.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` circles ` | ` array ` of (` string `) | Yes |  |  |
| ` lines ` | ` array ` of (` string `) | Yes |  |  |
| ` made ` | ` string ` | Yes | \`mark\` for one hole, \`line\` for two (a mark on each and a centre line), \`circle\` for more. |  |
| ` marks ` | ` array ` of (` string `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` circles `

- ` Array item ` — ` string `

### Structure: ` lines `

- ` Array item ` — ` string `

### Structure: ` marks `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.center_marks.from_holes` made from the picked holes, and the new records' ids.",
  "properties": {
    "circles": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "lines": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "made": {
      "description": "`mark` for one hole, `line` for two (a mark on each and a centre line), `circle` for more.",
      "type": "string"
    },
    "marks": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "made",
    "marks",
    "lines",
    "circles"
  ],
  "title": "MadeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: saved view id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); holes: 1 to 1024 face-on rim picks (one or two picks may also be open model arcs seen obliquely); overshoot_mm: on paper, how far each centre mark and radial line runs past its hole's rim, and a centre line past each hole's centre (its mark's arm already reaches past the rim); from_centre: true starts a pitch circle's radial lines at its centre (default false; no effect on one or two holes) → made (mark, line or circle) and the new ids. One hole makes a centre mark; two make a mark on each and a centre line between them; three or more make a pitch circle, as drawing.center_circle.add does. One undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.center_marks.from_holes",
  "label": "Add Center Marks from Holes",
  "panel": "",
  "params": "view: saved view id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); holes: 1 to 1024 face-on rim picks (one or two picks may also be open model arcs seen obliquely); overshoot_mm: on paper, how far each centre mark and radial line runs past its hole's rim, and a centre line past each hole's centre (its mark's arm already reaches past the rim); from_centre: true starts a pitch circle's radial lines at its centre (default false; no effect on one or two holes) → made (mark, line or circle) and the new ids. One hole makes a centre mark; two make a mark on each and a centre line between them; three or more make a pitch circle, as drawing.center_circle.add does. One undo step.",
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
