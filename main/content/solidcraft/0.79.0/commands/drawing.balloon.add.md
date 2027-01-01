{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.balloon.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.balloon.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.balloon.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.balloon.add.json)

## Input JSON Schema

What \`drawing.balloon.add\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The balloon's centre on paper, in millimetres from the view's centre. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` edge ` | [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) | Yes | The edge its arrow points at. \`path\` is a field of this object, not of the call: the ids of the occurrences its body is placed through, from the top (at least one), which is the part the balloon numbers. Example: \`\{"point": \[40, 0, 0\], "path": \[3\]\}\`. A design of one part, with no component, has no occurrence to name: place the part as a component first. |  |
| ` view ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes | An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms. |  |
| ` at_edge ` | [` AtEdge `](#input-json-schema-type-atedge) | No | Where its arrow ends on the edge: \`middle\` (the default) or \`picked\`, the edge's \`point\`. |  |
| ` parts_list ` | [` DrawingTableId `](#input-json-schema-type-drawingtableid) | No | The parts list it reads. Left out, its sheet's only one, else the drawing's only one. |  |


### Structure: ` at `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Input JSON Schema type AtEdge

` "middle" ` \| ` "picked" `

Where on its edge a balloon's arrow or a note's leader ends (#22195).

- ` oneOf 1 ` — ` "middle" `: The edge's middle.
- ` oneOf 2 ` — ` "picked" `: Where the edge was picked: its \`point\`, kept as a part of the edge's length from its start, so it follows the edge as the model changes.

#### Input JSON Schema type DrawingDimensionEdge

` array ` of (` number `) \| ` object `

An edge: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingTableId

` string `

A table's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type DrawingViewId

` string `

An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "AtEdge": {
      "description": "Where on its edge a balloon's arrow or a note's leader ends (#22195).",
      "oneOf": [
        {
          "const": "middle",
          "description": "The edge's middle.",
          "type": "string"
        },
        {
          "const": "picked",
          "description": "Where the edge was picked: its `point`, kept as a part of the edge's length from its start,\nso it follows the edge as the model changes.",
          "type": "string"
        }
      ]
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
    "DrawingTableId": {
      "description": "A table's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "DrawingViewId": {
      "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.balloon.add` takes.",
  "properties": {
    "at": {
      "description": "The balloon's centre on paper, in millimetres from the view's centre.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "at_edge": {
      "$ref": "#/$defs/AtEdge",
      "description": "Where its arrow ends on the edge: `middle` (the default) or `picked`, the edge's `point`."
    },
    "edge": {
      "$ref": "#/$defs/DrawingDimensionEdge",
      "description": "The edge its arrow points at. `path` is a field of this object, not of the call: the ids of\nthe occurrences its body is placed through, from the top (at least one), which is the part\nthe balloon numbers. Example: `{\"point\": [40, 0, 0], \"path\": [3]}`. A design of one part,\nwith no component, has no occurrence to name: place the part as a component first."
    },
    "parts_list": {
      "$ref": "#/$defs/DrawingTableId",
      "description": "The parts list it reads. Left out, its sheet's only one, else the drawing's only one."
    },
    "view": {
      "$ref": "#/$defs/DrawingViewId",
      "description": "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms."
    }
  },
  "required": [
    "view",
    "edge",
    "at"
  ],
  "title": "AddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A balloon as the model has it now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` balloon ` | ` string ` | Yes |  |  |
| ` exact ` | ` boolean ` | Yes | Its edge was found by exact history. |  |
| ` occurrence ` | ` array ` of (` integer `) | Yes | The part it numbers: the ids of the occurrences its edge's body is placed through. |  |
| ` record ` | ` not specified ` | Yes | The record, as the drawing saves it. |  |
| ` row_status ` | ` string ` | Yes | \`ok\`, \`no\_list\`, \`reference\`, \`no\_row\`, \`not\_found\` or \`unread\` (its list's design can't be read). |  |
| ` status ` | ` string ` | Yes | \`ok\`, \`ambiguous\`, \`suppressed\`, \`failed\` or \`lost\`. |  |
| ` view ` | ` string ` | Yes |  |  |
| ` candidates ` | ` array ` of ([` CandidateResult `](#output-json-schema-type-candidateresult)) | No | What its edge's name finds when ambiguous, or the leads when lost: never taken but by a repair. |  |
| ` choices ` | ` array ` of (` string `) | No | With no parts list to go by, the ones it could name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` item ` | ` string \| null ` | No | Its row's item in that list ("1.2"). |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` parts_list ` | ` string \| null ` | No | The parts list it reads. |  |
| ` point ` | ` array \| null ` | No | Where its arrow ends, the middle of its edge, in the design's frame. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` warnings ` | ` array ` of (` string `) | No |  |  |
| ` why ` | ` string \| null ` | No | Why it failed or is lost. |  |


### Structure: ` candidates `

- ` Array item ` — [` CandidateResult `](#output-json-schema-type-candidateresult)

### Structure: ` choices `

- ` Array item ` — ` string `

### Structure: ` occurrence `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` point `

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
  "description": "A balloon as the model has it now.",
  "properties": {
    "balloon": {
      "type": "string"
    },
    "candidates": {
      "description": "What its edge's name finds when ambiguous, or the leads when lost: never taken but by a repair.",
      "items": {
        "$ref": "#/$defs/CandidateResult"
      },
      "type": "array"
    },
    "choices": {
      "description": "With no parts list to go by, the ones it could name.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "exact": {
      "description": "Its edge was found by exact history.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "item": {
      "description": "Its row's item in that list (\"1.2\").",
      "type": [
        "string",
        "null"
      ]
    },
    "occurrence": {
      "description": "The part it numbers: the ids of the occurrences its edge's body is placed through.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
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
    "parts_list": {
      "description": "The parts list it reads.",
      "type": [
        "string",
        "null"
      ]
    },
    "point": {
      "description": "Where its arrow ends, the middle of its edge, in the design's frame.",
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
    "record": {
      "description": "The record, as the drawing saves it."
    },
    "row_status": {
      "description": "`ok`, `no_list`, `reference`, `no_row`, `not_found` or `unread` (its list's design can't be read).",
      "type": "string"
    },
    "status": {
      "description": "`ok`, `ambiguous`, `suppressed`, `failed` or `lost`.",
      "type": "string"
    },
    "view": {
      "type": "string"
    },
    "warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "why": {
      "description": "Why it failed or is lost.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "balloon",
    "view",
    "record",
    "occurrence",
    "status",
    "exact",
    "row_status"
  ],
  "title": "BalloonResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); edge: the edge its arrow points at, a point on it [x, y, z] in the design's frame, {point} or {body, index}, and `path` INSIDE it (not a top-level field), the occurrences its body is placed through, from the top (the part the balloon numbers; at least one; a design of one part has none, so place it as a component first), e.g. edge: {point: [40, 0, 0], path: [3]}; at: [x, y], the balloon's centre on paper in mm from the view's centre; parts_list?: the table it reads (default its sheet's only parts list, else the drawing's); at_edge?: middle (default: the arrow ends on the edge's middle) or picked (it ends at the edge's `point`, kept as a part of the edge's length) → what drawing.balloon.inspect answers for it. Saved by the edge's name, never the point picked; one on a part its view doesn't draw (its hide or source leaves it out) is refused. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.balloon.add",
  "label": "Add Balloon",
  "panel": "",
  "params": "view: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); edge: the edge its arrow points at, a point on it [x, y, z] in the design's frame, {point} or {body, index}, and `path` INSIDE it (not a top-level field), the occurrences its body is placed through, from the top (the part the balloon numbers; at least one; a design of one part has none, so place it as a component first), e.g. edge: {point: [40, 0, 0], path: [3]}; at: [x, y], the balloon's centre on paper in mm from the view's centre; parts_list?: the table it reads (default its sheet's only parts list, else the drawing's); at_edge?: middle (default: the arrow ends on the edge's middle) or picked (it ends at the edge's `point`, kept as a part of the edge's length) → what drawing.balloon.inspect answers for it. Saved by the edge's name, never the point picked; one on a part its view doesn't draw (its hide or source leaves it out) is refused. One undo step; no model is evaluated.",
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
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
