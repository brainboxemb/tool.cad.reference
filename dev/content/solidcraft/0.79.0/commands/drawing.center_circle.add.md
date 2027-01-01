{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.center_circle.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.center_circle.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.center_circle.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.center_circle.add.json)

Add Center Circle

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

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` circle ` | ` string ` | Yes |  |  |
| ` exact ` | ` boolean ` | Yes |  |  |
| ` record ` | ` any ` | Yes |  |  |
| ` status ` | ` string ` | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` candidates ` | ` array ` of ([` CandidateResult `](#output-json-schema-type-candidateresult)) | No |  |  |
| ` centre ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` holes ` | ` array ` of ([` HoleResult `](#output-json-schema-type-holeresult)) | No |  |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` radius_mm ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` warnings ` | ` array ` of (` string `) | No | Why its view no longer draws a referenced part, when changed after the annotation was added. |  |
| ` why ` | ` string \| null ` | No |  |  |


### Structure: ` candidates `

- ` Array item ` — [` CandidateResult `](#output-json-schema-type-candidateresult)

### Structure: ` centre `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` holes `

- ` Array item ` — [` HoleResult `](#output-json-schema-type-holeresult)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type CandidateResult

` object ` \| ` object ` \| ` object `

One of the things an ambiguous reference's name finds, or a lead a lost one lists: as it stands, a repair's pick.

- ` oneOf 1 ` — ` object `: An edge, as \`\{body, index\}\` names it.
    - ` edge ` — ` object ` (required in this object)
        - ` body ` — ` string ` (required in this object)
        - ` index ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 2 ` — ` object `: A point where the named edges meet, in the design's frame.
    - ` corner ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 3 ` — ` object `: A face, as \`\{body, index\}\` names it.
    - ` face ` — ` object ` (required in this object)
        - ` body ` — ` string ` (required in this object)
        - ` index ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.

#### Output JSON Schema type HoleResult

` object `

A hole the circle goes through: its centre in the design frame and its radius.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` centre ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` radius_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CandidateResult": {
      "description": "One of the things an ambiguous reference's name finds, or a lead a lost one lists: as it stands,\na repair's pick.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "An edge, as `{body, index}` names it.",
          "properties": {
            "edge": {
              "properties": {
                "body": {
                  "type": "string"
                },
                "index": {
                  "format": "uint",
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "body",
                "index"
              ],
              "type": "object"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A point where the named edges meet, in the design's frame.",
          "properties": {
            "corner": {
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
            }
          },
          "required": [
            "corner"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A face, as `{body, index}` names it.",
          "properties": {
            "face": {
              "properties": {
                "body": {
                  "type": "string"
                },
                "index": {
                  "format": "uint",
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "body",
                "index"
              ],
              "type": "object"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        }
      ]
    },
    "HoleResult": {
      "description": "A hole the circle goes through: its centre in the design frame and its radius.",
      "properties": {
        "centre": {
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
        "radius_mm": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "centre",
        "radius_mm"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "candidates": {
      "items": {
        "$ref": "#/$defs/CandidateResult"
      },
      "type": "array"
    },
    "centre": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "circle": {
      "type": "string"
    },
    "exact": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "holes": {
      "items": {
        "$ref": "#/$defs/HoleResult"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "radius_mm": {
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "record": true,
    "status": {
      "type": "string"
    },
    "view": {
      "type": "string"
    },
    "warnings": {
      "description": "Why its view no longer draws a referenced part, when changed after the annotation was added.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "why": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "circle",
    "view",
    "record",
    "status",
    "exact"
  ],
  "title": "CircleResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: saved view id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); holes: 3 to 1024 rim edge picks, each a circle seen face-on; overshoot_mm: how far each radial line runs past its hole on paper; from_centre: true starts each radial line at the circle's centre, out through its hole (default false: across the hole alone). The hole centres must lie on one circle within the bodies' tolerance: never a best fit. The view must draw the parts and show the assembled design. One undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.center_circle.add",
  "label": "Add Center Circle",
  "panel": "",
  "params": "view: saved view id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); holes: 3 to 1024 rim edge picks, each a circle seen face-on; overshoot_mm: how far each radial line runs past its hole on paper; from_centre: true starts each radial line at the circle's centre, out through its hole (default false: across the hole alone). The hole centres must lie on one circle within the bodies' tolerance: never a best fit. The view must draw the parts and show the assembled design. One undo step.",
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
