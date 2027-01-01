{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.note.inspect",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.note.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.note.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.note.inspect.json)

## Input JSON Schema

What \`drawing.note.inspect\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` note ` | [` DrawingNoteId `](#input-json-schema-type-drawingnoteid) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingNoteId

` string `

A note's id: 13 characters of lowercase Crockford base32.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingNoteId": {
      "description": "A note's id: 13 characters of lowercase Crockford base32.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.note.inspect` takes.",
  "properties": {
    "note": {
      "$ref": "#/$defs/DrawingNoteId"
    }
  },
  "required": [
    "note"
  ],
  "title": "InspectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A note as the model has it now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` exact ` | ` boolean ` | Yes | What it points at was found by exact history. |  |
| ` note ` | ` string ` | Yes |  |  |
| ` record ` | ` not specified ` | Yes | The record, as the drawing saves it. It has no \`align\` for a note saved before alignments. |  |
| ` status ` | ` string ` | Yes | \`ok\`, \`ambiguous\`, \`suppressed\` or \`lost\`. A note that points at nothing is always \`ok\`. |  |
| ` text ` | ` string ` | Yes | What it says now, each field read for its sheet: a field with no value says nothing. |  |
| ` align ` | ` string ` | No | Which end of its text sits at its place; absent for a note saved before alignments, whose block is centred on it with its lines starting at the block's left edge. | enum: ` ["left", "centre", "center", "right"] ` |
| ` branches ` | ` array ` of ([` BranchResult `](#output-json-schema-type-branchresult)) | No | Each branch, in order, as the model has it now: one lost loses only its own leader. |  |
| ` candidates ` | ` array ` of ([` CandidateResult `](#output-json-schema-type-candidateresult)) | No |  |  |
| ` fields ` | ` array ` of ([` FieldResult `](#output-json-schema-type-fieldresult)) | No | Each field it reads, in order, as its sheet reads it now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` layout ` | [` NoteLayoutResult `](#output-json-schema-type-notelayoutresult) \| ` null ` | No | Where it sits on its sheet now, the model read as it is now; none when it isn't drawn. |  |
| ` layout_why ` | ` string \| null ` | No | Why it has no layout, or no box for its text or a leader, when \`status\` doesn't already say it. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` point ` | ` array \| null ` | No | Where its leader ends, in the design's frame. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` warnings ` | ` array ` of (` string `) | No | What to know about it: a view edited since to leave out what its leader points at, or its text running off the paper. |  |
| ` why ` | ` string \| null ` | No | Why it is lost. |  |


### Structure: ` branches `

- ` Array item ` — [` BranchResult `](#output-json-schema-type-branchresult)

### Structure: ` candidates `

- ` Array item ` — [` CandidateResult `](#output-json-schema-type-candidateresult)

### Structure: ` fields `

- ` Array item ` — [` FieldResult `](#output-json-schema-type-fieldresult)

### Structure: ` layout `

- ` anyOf 1 ` — [` NoteLayoutResult `](#output-json-schema-type-notelayoutresult)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` point `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ArrowResult

` object `

An arrowhead of a dimension on its sheet.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` points ` | ` array ` of (` number `) | Yes | The unit direction it points in. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` tip ` | ` array ` of (` number `) | Yes | Its tip: paper millimetres from the sheet's lower-left corner. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` end ` | [` LineEnd `](#output-json-schema-type-lineend) \| ` null ` | No | The end of its dimension line it is at, whose style is the dimension's \`first\_end\` or \`second\_end\`; none for a note's. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BranchResult

` object `

One branch of a note, as the model has it now.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` exact ` | ` boolean ` | Yes | What it points at was found by exact history. |  |
| ` status ` | ` string ` | Yes | \`ok\`, \`ambiguous\`, \`suppressed\` or \`lost\`. |  |
| ` candidates ` | ` array ` of ([` CandidateResult `](#output-json-schema-type-candidateresult)) | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` point ` | ` array \| null ` | No | Where its leader ends, in the design's frame. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` why ` | ` string \| null ` | No | Why it is lost. |  |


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

#### Output JSON Schema type FieldResult

` object `

One field a note, or a placed symbol's text, reads.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` key ` | ` string ` | Yes |  |  |
| ` source ` | ` string ` | Yes | \`component\`, \`drawing\`, \`sheet\`, \`revision\`, or \`prompt\` for a placed symbol's. |  |
| ` state ` | ` string ` | Yes | \`shown\`; \`empty\`: its source has no value for it; \`lost\`: its sheet documents a component the design no longer has; or \`unknown\`: its source has no such field. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` value ` | ` string \| null ` | No | What it shows, when shown. |  |
| ` why ` | ` string \| null ` | No | Why it is unknown. |  |


#### Output JSON Schema type LineEnd

` string `

Which end of a dimension line an arrow is at, by what the dimension measures and not by where it is drawn: the first is at the first thing it names (a baseline set's origin, the link's earlier point in a chain), and on a radius or a diameter at the rim nearest its text. enum: ` ["first", "second"] `


#### Output JSON Schema type NoteLayoutResult

` object `

Where a note's parts sit on its sheet, in paper millimetres from the sheet's lower-left corner (the frame of \`drawing.scene\`), as the sheet draws them.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` arrows ` | ` array ` of ([` ArrowResult `](#output-json-schema-type-arrowresult)) | Yes | Each leader's arrowhead, in the same order. |  |
| ` leaders ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Each leader found, in order (its anchor's first, then its branches'): from its arrow's tip through its elbow to its end by the text, its landing included, before the arrowhead stops its line at its base. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` text_box ` | ` array \| null ` | No | Its set text's box (its lines' height and measured width): start and end along its foot, then end and start along its top. None when its text can't be set. | minItems: ` 4 `; maxItems: ` 4 ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ArrowResult": {
      "description": "An arrowhead of a dimension on its sheet.",
      "properties": {
        "end": {
          "anyOf": [
            {
              "$ref": "#/$defs/LineEnd"
            },
            {
              "type": "null"
            }
          ],
          "description": "The end of its dimension line it is at, whose style is the dimension's `first_end` or\n`second_end`; none for a note's."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "points": {
          "description": "The unit direction it points in.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "tip": {
          "description": "Its tip: paper millimetres from the sheet's lower-left corner.",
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
        "tip",
        "points"
      ],
      "type": "object"
    },
    "BranchResult": {
      "description": "One branch of a note, as the model has it now.",
      "properties": {
        "candidates": {
          "items": {
            "$ref": "#/$defs/CandidateResult"
          },
          "type": "array"
        },
        "exact": {
          "description": "What it points at was found by exact history.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "Where its leader ends, in the design's frame.",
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
        "status": {
          "description": "`ok`, `ambiguous`, `suppressed` or `lost`.",
          "type": "string"
        },
        "why": {
          "description": "Why it is lost.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "status",
        "exact"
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
    "FieldResult": {
      "description": "One field a note, or a placed symbol's text, reads.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "key": {
          "type": "string"
        },
        "source": {
          "description": "`component`, `drawing`, `sheet`, `revision`, or `prompt` for a placed symbol's.",
          "type": "string"
        },
        "state": {
          "description": "`shown`; `empty`: its source has no value for it; `lost`: its sheet documents a component\nthe design no longer has; or `unknown`: its source has no such field.",
          "type": "string"
        },
        "value": {
          "description": "What it shows, when shown.",
          "type": [
            "string",
            "null"
          ]
        },
        "why": {
          "description": "Why it is unknown.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "source",
        "key",
        "state"
      ],
      "type": "object"
    },
    "LineEnd": {
      "description": "Which end of a dimension line an arrow is at, by what the dimension measures and not by where it\nis drawn: the first is at the first thing it names (a baseline set's origin, the link's earlier\npoint in a chain), and on a radius or a diameter at the rim nearest its text.",
      "enum": [
        "first",
        "second"
      ],
      "type": "string"
    },
    "NoteLayoutResult": {
      "description": "Where a note's parts sit on its sheet, in paper millimetres from the sheet's lower-left corner (the\nframe of `drawing.scene`), as the sheet draws them.",
      "properties": {
        "arrows": {
          "description": "Each leader's arrowhead, in the same order.",
          "items": {
            "$ref": "#/$defs/ArrowResult"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "leaders": {
          "description": "Each leader found, in order (its anchor's first, then its branches'): from its arrow's tip\nthrough its elbow to its end by the text, its landing included, before the arrowhead stops its\nline at its base.",
          "items": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "type": "array"
          },
          "type": "array"
        },
        "text_box": {
          "description": "Its set text's box (its lines' height and measured width): start and end along its foot, then\nend and start along its top. None when its text can't be set.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "maxItems": 4,
          "minItems": 4,
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "leaders",
        "arrows"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A note as the model has it now.",
  "properties": {
    "align": {
      "description": "Which end of its text sits at its place; absent for a note saved before alignments, whose block is centred\non it with its lines starting at the block's left edge.",
      "enum": [
        "left",
        "centre",
        "center",
        "right"
      ],
      "type": "string"
    },
    "branches": {
      "description": "Each branch, in order, as the model has it now: one lost loses only its own leader.",
      "items": {
        "$ref": "#/$defs/BranchResult"
      },
      "type": "array"
    },
    "candidates": {
      "items": {
        "$ref": "#/$defs/CandidateResult"
      },
      "type": "array"
    },
    "exact": {
      "description": "What it points at was found by exact history.",
      "type": "boolean"
    },
    "fields": {
      "description": "Each field it reads, in order, as its sheet reads it now.",
      "items": {
        "$ref": "#/$defs/FieldResult"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "layout": {
      "anyOf": [
        {
          "$ref": "#/$defs/NoteLayoutResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where it sits on its sheet now, the model read as it is now; none when it isn't drawn."
    },
    "layout_why": {
      "description": "Why it has no layout, or no box for its text or a leader, when `status` doesn't already say it.",
      "type": [
        "string",
        "null"
      ]
    },
    "note": {
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "point": {
      "description": "Where its leader ends, in the design's frame.",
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
      "description": "The record, as the drawing saves it. It has no `align` for a note saved before alignments."
    },
    "status": {
      "description": "`ok`, `ambiguous`, `suppressed` or `lost`. A note that points at nothing is always `ok`.",
      "type": "string"
    },
    "text": {
      "description": "What it says now, each field read for its sheet: a field with no value says nothing.",
      "type": "string"
    },
    "warnings": {
      "description": "What to know about it: a view edited since to leave out what its leader points at, or its\ntext running off the paper.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "why": {
      "description": "Why it is lost.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "note",
    "record",
    "status",
    "exact",
    "text"
  ],
  "title": "NoteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
note: its id → {note, align?: left, centre or right (none for a note saved before alignments, whose block is centred on at), record: as saved, status: ok, ambiguous, suppressed or lost, why?, point?: where its leader ends, in the design's frame, exact, candidates?: [{edge: {body, index}}], branches?: [{status, why?, point?, exact, candidates?}] (a lost one loses only its own leader), text: what it says now, its fields read for its sheet, fields?: [{source, key, state: shown, empty, lost (its sheet documents a component the design no longer has) or unknown (its source has no such field), value?, why?}], warnings?: its view edited since to leave out a part a leader points at, or its text, by its alignment at `at`, running off the paper, layout?: where it sits on its sheet now, in paper mm from the sheet's lower-left corner: {leaders: [[[x, y], ..]] each from its arrow's tip through its elbow to its end by the text, its landing included, arrows: [{tip, points: the unit direction}], text_box?: [4 corners]: start and end along its foot, then end and start along its top} (none when it isn't drawn; none while its text waits for a font, which is never waited for here), layout_why?: why it has no layout, or no box for its text, or a leader, when status doesn't say}. A lost reference keeps the note and its text in place, without a leader. Read-only; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.note.inspect",
  "label": "Inspect Note",
  "panel": "",
  "params": "note: its id → {note, align?: left, centre or right (none for a note saved before alignments, whose block is centred on at), record: as saved, status: ok, ambiguous, suppressed or lost, why?, point?: where its leader ends, in the design's frame, exact, candidates?: [{edge: {body, index}}], branches?: [{status, why?, point?, exact, candidates?}] (a lost one loses only its own leader), text: what it says now, its fields read for its sheet, fields?: [{source, key, state: shown, empty, lost (its sheet documents a component the design no longer has) or unknown (its source has no such field), value?, why?}], warnings?: its view edited since to leave out a part a leader points at, or its text, by its alignment at `at`, running off the paper, layout?: where it sits on its sheet now, in paper mm from the sheet's lower-left corner: {leaders: [[[x, y], ..]] each from its arrow's tip through its elbow to its end by the text, its landing included, arrows: [{tip, points: the unit direction}], text_box?: [4 corners]: start and end along its foot, then end and start along its top} (none when it isn't drawn; none while its text waits for a font, which is never waited for here), layout_why?: why it has no layout, or no box for its text, or a leader, when status doesn't say}. A lost reference keeps the note and its text in place, without a leader. Read-only; no model is evaluated.",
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
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
