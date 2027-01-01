{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.manual_weld.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.manual_weld.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.manual_weld.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.manual_weld.add.json)

Add Manual Weld Symbol

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The symbol's elbow, in millimetres of paper from the view's centre. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` controls ` | [` ManualWeldControlsParam `](#input-json-schema-type-manualweldcontrolsparam) | Yes |  |  |
| ` view ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes |  |  |
| ` weld ` | [` SymbolSchema `](#input-json-schema-type-symbolschema) | Yes |  |  |
| ` dry_run ` | ` boolean ` | No | Check and answer without adding. | default: ` false ` |
| ` system_b ` | ` boolean \| null ` | No | ISO 2553 system B (default false, system A): drawn only on an ISO-profile drawing — the drawing's drafting profile otherwise decides the convention (AWS A2.4 on \`asme\_y14\_5\`), and the choice is kept for when the profile is ISO again. | default: ` null ` |


### Structure: ` at `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Input JSON Schema type Contour

` string `

enum: ` ["flush", "convex", "concave"] `


#### Input JSON Schema type DrawingDimensionEdge

` array ` of (` number `) \| ` object `

An edge: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingDimensionFace

` array ` of (` number `) \| ` object `

A face: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's faces as the model lists them), with path? as an edge's.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingViewId

` string `

An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.


#### Input JSON Schema type Intermittent

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` pitch_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` count ` | ` integer \| null ` | No |  | minimum: ` 0 `; maximum: ` 65535 `; format: ` "uint16" ` |


#### Input JSON Schema type ManualWeldControlsParam

` object ` \| ` object `

What a weld symbol points at: \`\{edge: pick\}\` a model edge of the view (a face seen edge-on shows as one), or \`\{face: \{face: pick, end: \[x, y\]\}\}\` a curved face by its outline with the leader's end on paper from the view's centre. Dimensions are not accepted.

- ` oneOf 1 ` — ` object `
    - ` edge ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)
- ` oneOf 2 ` — ` object `
    - ` face ` — ` object ` (required in this object)
        - ` end ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
            - ` Array item ` — ` number `: format: ` "double" `
        - ` face ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object)

#### Input JSON Schema type SymbolKind

` string `

enum: ` ["fillet", "square_butt", "single_v_butt"] `


#### Input JSON Schema type SymbolSchema

` object `

Optional manufacturing symbol, independent of bead geometry.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` all_round ` | ` boolean ` | Yes |  |  |
| ` field ` | ` boolean ` | Yes |  |  |
| ` arrow_side ` | [` SymbolSide `](#input-json-schema-type-symbolside) \| ` null ` | No |  |  |
| ` other_side ` | [` SymbolSide `](#input-json-schema-type-symbolside) \| ` null ` | No |  |  |
| ` tail ` | ` string \| null ` | No |  |  |


#### Input JSON Schema type SymbolSide

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` SymbolKind `](#input-json-schema-type-symbolkind) | Yes |  |  |
| ` contour ` | [` Contour `](#input-json-schema-type-contour) \| ` null ` | No |  |  |
| ` intermittent ` | [` Intermittent `](#input-json-schema-type-intermittent) \| ` null ` | No |  |  |
| ` length_mm ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` size ` | [` SymbolSize `](#input-json-schema-type-symbolsize) \| ` null ` | No |  |  |


#### Input JSON Schema type SymbolSize

` object ` \| ` object ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` object `
    - ` kind ` — ` "leg" ` (required in this object)
    - ` mm ` — ` number ` (required in this object): format: ` "double" `
- ` oneOf 2 ` — ` object `
    - ` kind ` — ` "throat" ` (required in this object)
    - ` mm ` — ` number ` (required in this object): format: ` "double" `
- ` oneOf 3 ` — ` object `
    - ` kind ` — ` "deep_penetration_throat" ` (required in this object)
    - ` mm ` — ` object ` (required in this object)
        - ` nominal_mm ` — ` number ` (required in this object): format: ` "double" `
        - ` total_mm ` — ` number ` (required in this object): format: ` "double" `
- ` oneOf 4 ` — ` object `
    - ` kind ` — ` "butt_penetration" ` (required in this object)
    - ` mm ` — ` number ` (required in this object): format: ` "double" `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Contour": {
      "enum": [
        "flush",
        "convex",
        "concave"
      ],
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
    },
    "DrawingDimensionFace": {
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
      "description": "A face: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's faces as the model lists them), with path? as an edge's."
    },
    "DrawingViewId": {
      "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
      "type": "string"
    },
    "Intermittent": {
      "additionalProperties": false,
      "properties": {
        "count": {
          "format": "uint16",
          "maximum": 65535,
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "pitch_mm": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "pitch_mm"
      ],
      "type": "object"
    },
    "ManualWeldControlsParam": {
      "description": "What a weld symbol points at: `{edge: pick}` a model edge of the view (a face seen edge-on\nshows as one), or `{face: {face: pick, end: [x, y]}}` a curved face by its outline with the\nleader's end on paper from the view's centre. Dimensions are not accepted.",
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "edge": {
              "$ref": "#/$defs/DrawingDimensionEdge"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "face": {
              "additionalProperties": false,
              "properties": {
                "end": {
                  "items": {
                    "format": "double",
                    "type": "number"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "face": {
                  "$ref": "#/$defs/DrawingDimensionFace"
                }
              },
              "required": [
                "face",
                "end"
              ],
              "type": "object"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        }
      ]
    },
    "SymbolKind": {
      "enum": [
        "fillet",
        "square_butt",
        "single_v_butt"
      ],
      "type": "string"
    },
    "SymbolSchema": {
      "additionalProperties": false,
      "description": "Optional manufacturing symbol, independent of bead geometry.",
      "properties": {
        "all_round": {
          "type": "boolean"
        },
        "arrow_side": {
          "anyOf": [
            {
              "$ref": "#/$defs/SymbolSide"
            },
            {
              "type": "null"
            }
          ]
        },
        "field": {
          "type": "boolean"
        },
        "other_side": {
          "anyOf": [
            {
              "$ref": "#/$defs/SymbolSide"
            },
            {
              "type": "null"
            }
          ]
        },
        "tail": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "all_round",
        "field"
      ],
      "type": "object"
    },
    "SymbolSide": {
      "additionalProperties": false,
      "properties": {
        "contour": {
          "anyOf": [
            {
              "$ref": "#/$defs/Contour"
            },
            {
              "type": "null"
            }
          ]
        },
        "intermittent": {
          "anyOf": [
            {
              "$ref": "#/$defs/Intermittent"
            },
            {
              "type": "null"
            }
          ]
        },
        "kind": {
          "$ref": "#/$defs/SymbolKind"
        },
        "length_mm": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "size": {
          "anyOf": [
            {
              "$ref": "#/$defs/SymbolSize"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [
        "kind"
      ],
      "type": "object"
    },
    "SymbolSize": {
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "leg",
              "type": "string"
            },
            "mm": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "kind",
            "mm"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "throat",
              "type": "string"
            },
            "mm": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "kind",
            "mm"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "deep_penetration_throat",
              "type": "string"
            },
            "mm": {
              "additionalProperties": false,
              "properties": {
                "nominal_mm": {
                  "format": "double",
                  "type": "number"
                },
                "total_mm": {
                  "format": "double",
                  "type": "number"
                }
              },
              "required": [
                "total_mm",
                "nominal_mm"
              ],
              "type": "object"
            }
          },
          "required": [
            "kind",
            "mm"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "butt_penetration",
              "type": "string"
            },
            "mm": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "kind",
            "mm"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "at": {
      "description": "The symbol's elbow, in millimetres of paper from the view's centre.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "controls": {
      "$ref": "#/$defs/ManualWeldControlsParam"
    },
    "dry_run": {
      "default": false,
      "description": "Check and answer without adding.",
      "type": "boolean"
    },
    "system_b": {
      "default": null,
      "description": "ISO 2553 system B (default false, system A): drawn only on an ISO-profile drawing — the\ndrawing's drafting profile otherwise decides the convention (AWS A2.4 on `asme_y14_5`), and\nthe choice is kept for when the profile is ISO again.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "view": {
      "$ref": "#/$defs/DrawingViewId"
    },
    "weld": {
      "$ref": "#/$defs/SymbolSchema"
    }
  },
  "required": [
    "view",
    "controls",
    "at",
    "weld"
  ],
  "title": "ManualWeldAddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drawn_to ` | ` string ` | Yes | The convention the sheet draws it in now, from the drawing's drafting profile: \`iso2553\_2019\_a\`, \`iso2553\_2019\_b\` or \`aws\_a2\_4\_2020\`. |  |
| ` record ` | ` any ` | Yes |  |  |
| ` status ` | ` string ` | Yes | Its reference's status: ok, lost, ambiguous, suppressed or failed. |  |
| ` view ` | ` string ` | Yes |  |  |
| ` weld ` | ` string ` | Yes |  |  |
| ` attention ` | ` array ` of (` string `) | No | Why it needs attention, each in a sentence: its reference or a refused symbol. |  |
| ` dry_run ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` text ` | ` string \| null ` | No | Semantic summary of the weld symbol, when valid. |  |


### Structure: ` attention `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "attention": {
      "description": "Why it needs attention, each in a sentence: its reference or a refused symbol.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "drawn_to": {
      "description": "The convention the sheet draws it in now, from the drawing's drafting profile:\n`iso2553_2019_a`, `iso2553_2019_b` or `aws_a2_4_2020`.",
      "type": "string"
    },
    "dry_run": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "record": true,
    "status": {
      "description": "Its reference's status: ok, lost, ambiguous, suppressed or failed.",
      "type": "string"
    },
    "text": {
      "description": "Semantic summary of the weld symbol, when valid.",
      "type": [
        "string",
        "null"
      ]
    },
    "view": {
      "type": "string"
    },
    "weld": {
      "type": "string"
    }
  },
  "required": [
    "weld",
    "view",
    "record",
    "drawn_to",
    "status"
  ],
  "title": "ManualWeldResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); controls: {edge: pick} or {face: {face: pick, end: [x, y]}} (no dimension); at: [x, y] the symbol's elbow, paper mm from the view's centre; weld: {arrow_side?, other_side?, all_round, field, tail?}; system_b?: ISO 2553 system B instead of system A (default false; drawn only on an ISO-profile drawing — the drawing's drafting profile otherwise picks the convention: AWS A2.4 on asme_y14_5, ISO 2553-A, identification line below, elsewhere); dry_run? → {weld, view, record, drawn_to, text?, status, attention, dry_run}. One undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.manual_weld.add",
  "label": "Add Manual Weld Symbol",
  "panel": "",
  "params": "view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); controls: {edge: pick} or {face: {face: pick, end: [x, y]}} (no dimension); at: [x, y] the symbol's elbow, paper mm from the view's centre; weld: {arrow_side?, other_side?, all_round, field, tail?}; system_b?: ISO 2553 system B instead of system A (default false; drawn only on an ISO-profile drawing — the drawing's drafting profile otherwise picks the convention: AWS A2.4 on asme_y14_5, ISO 2553-A, identification line below, elsewhere); dry_run? → {weld, view, record, drawn_to, text?, status, attention, dry_run}. One undo step.",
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
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
