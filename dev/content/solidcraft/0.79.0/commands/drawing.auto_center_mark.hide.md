{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.auto_center_mark.hide",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.auto_center_mark.hide.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.auto_center_mark.hide.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.auto_center_mark.hide.json)

Hide Automatic Center Mark

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The point on the sheet, in paper millimetres from its lower-left corner. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` view ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes |  |  |
| ` band_mm ` | ` number \| null ` | No | How near the point a mark's stroke may be, in paper millimetres; 1 when left out. | default: ` null `; format: ` "double" ` |


### Structure: ` at `

- ` Array item ` — ` number `: format: ` "double" `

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
  "properties": {
    "at": {
      "description": "The point on the sheet, in paper millimetres from its lower-left corner.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "band_mm": {
      "default": null,
      "description": "How near the point a mark's stroke may be, in paper millimetres; 1 when left out.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "view": {
      "$ref": "#/$defs/DrawingViewId"
    }
  },
  "required": [
    "view",
    "at"
  ],
  "title": "HideParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` boolean ` | Yes |  |  |
| ` enabled ` | ` boolean ` | Yes |  |  |
| ` exclusions ` | ` array ` of ([` ExclusionResult `](#output-json-schema-type-exclusionresult)) | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` bolt_circles ` | ` array ` of ([` BoltCircleResult `](#output-json-schema-type-boltcircleresult)) | No | The bolt circles the view's holes make, while its kinds draw them, read before exclusions: each is drawn while any of its holes' marks isn't hidden. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` grid_lines ` | ` array ` of ([` GridLineResult `](#output-json-schema-type-gridlineresult)) | No | The centre lines through the rows and columns of the view's hole grids, while its kinds draw them, read before exclusions: each is drawn while any of its holes' marks isn't hidden. |  |
| ` kinds ` | ` not specified ` | No | The kinds the view draws now, while its marks are on, as \`KindsParams\` names them. |  |
| ` no_bolt_circle ` | ` array ` of ([` NoBoltCircleResult `](#output-json-schema-type-noboltcircleresult)) | No | Each placed body whose holes make no bolt circle, and why. |  |
| ` own_kinds ` | ` boolean ` | No | Whether the view keeps kinds of its own; false: it follows its parent's, then the drawing's. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` reason ` | ` string \| null ` | No | Why automatic marks cannot be scanned from the model as it is now, while the rule is on. A deferred drawing's sheet may still show its last marks until \`drawing.update\`. |  |


### Structure: ` bolt_circles `

- ` Array item ` — [` BoltCircleResult `](#output-json-schema-type-boltcircleresult)

### Structure: ` exclusions `

- ` Array item ` — [` ExclusionResult `](#output-json-schema-type-exclusionresult)

### Structure: ` grid_lines `

- ` Array item ` — [` GridLineResult `](#output-json-schema-type-gridlineresult)

### Structure: ` no_bolt_circle `

- ` Array item ` — [` NoBoltCircleResult `](#output-json-schema-type-noboltcircleresult)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type BoltCircleResult

` object `

A bolt circle: a circle through the centres of holes laid evenly round it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` centre ` | ` array ` of (` number `) | Yes | Its centre, in model millimetres. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` diameter ` | ` number ` | Yes | Its diameter, in model millimetres. | format: ` "double" ` |
| ` marks ` | ` integer ` | Yes | How many automatic marks it passes through. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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

#### Output JSON Schema type ExclusionResult

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` exact ` | ` boolean ` | Yes |  |  |
| ` reference ` | ` any ` | Yes |  |  |
| ` status ` | ` string ` | Yes |  |  |
| ` candidates ` | ` array ` of ([` CandidateResult `](#output-json-schema-type-candidateresult)) | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` why ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type GridLineResult

` object `

A centre line through one row or one column of a hole grid.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` ends ` | ` array ` of (` array ` of (` number `)) | Yes | Its ends, the centres of the first and the last hole on it, in model millimetres. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` marks ` | ` integer ` | Yes | How many automatic marks it passes through. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NoBoltCircleResult

` object `

A placed body's holes that make no bolt circle.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` holes ` | ` integer ` | Yes | How many hole centres it has in the view, holes on one centre counted once. | minimum: ` 0 `; format: ` "uint" ` |
| ` why ` | ` string ` | Yes |  |  |
| ` body ` | ` string \| null ` | No | The body's name; absent for marks that name no body. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` path ` | ` array ` of (` string `) | No | The occurrences the body is placed through, from the top; empty for the design's own body. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BoltCircleResult": {
      "description": "A bolt circle: a circle through the centres of holes laid evenly round it.",
      "properties": {
        "centre": {
          "description": "Its centre, in model millimetres.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "diameter": {
          "description": "Its diameter, in model millimetres.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "marks": {
          "description": "How many automatic marks it passes through.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "centre",
        "diameter",
        "marks"
      ],
      "type": "object"
    },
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
    "ExclusionResult": {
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
        "reference": true,
        "status": {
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
        "reference",
        "status",
        "exact"
      ],
      "type": "object"
    },
    "GridLineResult": {
      "description": "A centre line through one row or one column of a hole grid.",
      "properties": {
        "ends": {
          "description": "Its ends, the centres of the first and the last hole on it, in model millimetres.",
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
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "marks": {
          "description": "How many automatic marks it passes through.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "ends",
        "marks"
      ],
      "type": "object"
    },
    "NoBoltCircleResult": {
      "description": "A placed body's holes that make no bolt circle.",
      "properties": {
        "body": {
          "description": "The body's name; absent for marks that name no body.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "holes": {
          "description": "How many hole centres it has in the view, holes on one centre counted once.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "path": {
          "description": "The occurrences the body is placed through, from the top; empty for the design's own body.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "why": {
          "type": "string"
        }
      },
      "required": [
        "holes",
        "why"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "bolt_circles": {
      "description": "The bolt circles the view's holes make, while its kinds draw them, read before exclusions:\neach is drawn while any of its holes' marks isn't hidden.",
      "items": {
        "$ref": "#/$defs/BoltCircleResult"
      },
      "type": "array"
    },
    "changed": {
      "type": "boolean"
    },
    "enabled": {
      "type": "boolean"
    },
    "exclusions": {
      "items": {
        "$ref": "#/$defs/ExclusionResult"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "grid_lines": {
      "description": "The centre lines through the rows and columns of the view's hole grids, while its kinds draw\nthem, read before exclusions: each is drawn while any of its holes' marks isn't hidden.",
      "items": {
        "$ref": "#/$defs/GridLineResult"
      },
      "type": "array"
    },
    "kinds": {
      "description": "The kinds the view draws now, while its marks are on, as `KindsParams` names them."
    },
    "no_bolt_circle": {
      "description": "Each placed body whose holes make no bolt circle, and why.",
      "items": {
        "$ref": "#/$defs/NoBoltCircleResult"
      },
      "type": "array"
    },
    "own_kinds": {
      "description": "Whether the view keeps kinds of its own; false: it follows its parent's, then the drawing's.",
      "type": "boolean"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "reason": {
      "description": "Why automatic marks cannot be scanned from the model as it is now, while the rule is on. A\ndeferred drawing's sheet may still show its last marks until `drawing.update`.",
      "type": [
        "string",
        "null"
      ]
    },
    "view": {
      "type": "string"
    }
  },
  "required": [
    "view",
    "enabled",
    "exclusions",
    "changed"
  ],
  "title": "RuleResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); at: [x, y] on its sheet, paper mm from the lower-left corner; band_mm?: 0 to 50, 1 when left out. Hides the automatic centre mark or line of the view drawn nearest the point, within the band, by excluding its first rim (as drawing.auto_center_mark.exclude does), so it stays hidden when the view's kinds change. A bolt circle or a hole grid's centre line goes when its holes' marks are hidden. One undo step. The answer is inspect's.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "delete",
  "id": "drawing.auto_center_mark.hide",
  "label": "Hide Automatic Center Mark",
  "panel": "",
  "params": "view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); at: [x, y] on its sheet, paper mm from the lower-left corner; band_mm?: 0 to 50, 1 when left out. Hides the automatic centre mark or line of the view drawn nearest the point, within the band, by excluding its first rim (as drawing.auto_center_mark.exclude does), so it stays hidden when the view's kinds change. A bolt circle or a hole grid's centre line goes when its holes' marks are hidden. One undo step. The answer is inspect's.",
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
