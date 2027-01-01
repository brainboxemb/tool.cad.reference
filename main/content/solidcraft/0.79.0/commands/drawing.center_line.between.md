{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.center_line.between",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.center_line.between.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.center_line.between.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.center_line.between.json)

## Input JSON Schema

A centre line between two straight edges of one view: midway between them when they are parallel, otherwise halving the angle between them.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) | Yes | The first straight edge. |  |
| ` b ` | [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) | Yes | The second straight edge. |  |
| ` overshoot_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` view ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes |  |  |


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
  "description": "A centre line between two straight edges of one view: midway between them when they are\nparallel, otherwise halving the angle between them.",
  "properties": {
    "a": {
      "$ref": "#/$defs/DrawingDimensionEdge",
      "description": "The first straight edge."
    },
    "b": {
      "$ref": "#/$defs/DrawingDimensionEdge",
      "description": "The second straight edge."
    },
    "overshoot_mm": {
      "format": "double",
      "type": "number"
    },
    "view": {
      "$ref": "#/$defs/DrawingViewId"
    }
  },
  "required": [
    "view",
    "a",
    "b",
    "overshoot_mm"
  ],
  "title": "BetweenParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` exact ` | ` boolean ` | Yes |  |  |
| ` line ` | ` string ` | Yes |  |  |
| ` record ` | ` any ` | Yes |  |  |
| ` status ` | ` string ` | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` candidates ` | ` array ` of ([` CandidateResult `](#output-json-schema-type-candidateresult)) | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` points ` | ` array \| null ` | No |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` warnings ` | ` array ` of (` string `) | No | Why its view no longer draws a referenced part, when changed after the annotation was added. |  |
| ` why ` | ` string \| null ` | No |  |  |


### Structure: ` candidates `

- ` Array item ` — [` CandidateResult `](#output-json-schema-type-candidateresult)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` points `

- ` Array item ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: format: ` "double" `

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
    "exact": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "line": {
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "points": {
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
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
    "line",
    "view",
    "record",
    "status",
    "exact"
  ],
  "title": "LineResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: saved view id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); a and b: straight edge picks; overshoot_mm: extension on paper at each end. Parallel edges get the line midway between them, other edges the line halving the angle between them; either runs over the length both edges share in the view. Refused when an edge isn't straight or is seen end on, when the edges lie on one line or share no length, or when it names one edge twice. The view must draw both parts and show the assembled design. One undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.center_line.between",
  "label": "Add Center Line Between Edges",
  "panel": "",
  "params": "view: saved view id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); a and b: straight edge picks; overshoot_mm: extension on paper at each end. Parallel edges get the line midway between them, other edges the line halving the angle between them; either runs over the length both edges share in the view. Refused when an edge isn't straight or is seen end on, when the edges lie on one line or share no length, or when it names one edge twice. The view must draw both parts and show the assembled design. One undo step.",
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
