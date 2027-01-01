{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.center_mark.align",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.center_mark.align.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.center_mark.align.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.center_mark.align.json)

## Input JSON Schema

Centre marks of one view turned to lie along a straight edge, or put back on the sheet's axes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` marks ` | ` array ` of ([` DrawingCentreMarkId `](#input-json-schema-type-drawingcentremarkid)) | Yes | The marks, each once, all on one view. |  |
| ` edge ` | [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) \| ` null ` | No | The straight edge they lie along, drawn in their view; left out or null puts them back on the sheet's axes. |  |


### Structure: ` edge `

- ` anyOf 1 ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge)
- ` anyOf 2 ` — ` null `

### Structure: ` marks `

- ` Array item ` — [` DrawingCentreMarkId `](#input-json-schema-type-drawingcentremarkid)

### Referenced types

#### Input JSON Schema type DrawingCentreMarkId

` string `

Centre mark id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type DrawingDimensionEdge

` array ` of (` number `) \| ` object `

An edge: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingCentreMarkId": {
      "description": "Centre mark id, in lowercase Crockford base32",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Centre marks of one view turned to lie along a straight edge, or put back on the sheet's axes.",
  "properties": {
    "edge": {
      "anyOf": [
        {
          "$ref": "#/$defs/DrawingDimensionEdge"
        },
        {
          "type": "null"
        }
      ],
      "description": "The straight edge they lie along, drawn in their view; left out or null puts them back on\nthe sheet's axes."
    },
    "marks": {
      "description": "The marks, each once, all on one view.",
      "items": {
        "$ref": "#/$defs/DrawingCentreMarkId"
      },
      "type": "array"
    }
  },
  "required": [
    "marks"
  ],
  "title": "AlignParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The marks an alignment named, and those whose alignment it changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes |  |  |
| ` marks ` | ` array ` of (` string `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` marks `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The marks an alignment named, and those whose alignment it changed.",
  "properties": {
    "changed": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "marks": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "marks",
    "changed"
  ],
  "title": "AlignResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
marks: [id], 1 to 10000, each once, all on one view; edge?: a straight edge pick drawn in their view (left out or null: back on the sheet's axes) → {marks, changed: the marks whose alignment changed}. Each mark turns to lie along the edge as its view shows it, its +x arm along the edge's way nearest the sheet's +x, and turns with the edge as the model changes; an edge later lost, curved or seen end on leaves it on the sheet's axes, with a warning in its inspect reply. Refused when the edge isn't straight or is seen end on in the view. One undo step if changed.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.center_mark.align",
  "label": "Align Center Marks to Edge",
  "panel": "",
  "params": "marks: [id], 1 to 10000, each once, all on one view; edge?: a straight edge pick drawn in their view (left out or null: back on the sheet's axes) → {marks, changed: the marks whose alignment changed}. Each mark turns to lie along the edge as its view shows it, its +x arm along the edge's way nearest the sheet's +x, and turns with the edge as the model changes; an edge later lost, curved or seen end on leaves it on the sheet's axes, with a warning in its inspect reply. Refused when the edge isn't straight or is seen end on in the view. One undo step if changed.",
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
| 0.75.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
