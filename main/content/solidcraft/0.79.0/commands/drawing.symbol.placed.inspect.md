{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.symbol.placed.inspect",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.symbol.placed.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.symbol.placed.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.symbol.placed.inspect.json)

## Input JSON Schema

What \`drawing.symbol.placed.inspect\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` placement ` | [` DrawingPlacedSymbolId `](#input-json-schema-type-drawingplacedsymbolid) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingPlacedSymbolId

` string `

A placed symbol's id: 13 characters of lowercase Crockford base32.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingPlacedSymbolId": {
      "description": "A placed symbol's id: 13 characters of lowercase Crockford base32.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.symbol.placed.inspect` takes.",
  "properties": {
    "placement": {
      "$ref": "#/$defs/DrawingPlacedSymbolId"
    }
  },
  "required": [
    "placement"
  ],
  "title": "PlacedInspectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A placement as the model has it now, as \`drawing.note.inspect\` gives a note.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` exact ` | ` boolean ` | Yes | What it points at was found by exact history. |  |
| ` placement ` | ` string ` | Yes |  |  |
| ` record ` | ` not specified ` | Yes | The record, as the drawing saves it (its angle in radians). |  |
| ` status ` | ` string ` | Yes | \`ok\`, \`ambiguous\`, \`suppressed\` or \`lost\`. A placement that points at nothing is always \`ok\`. |  |
| ` texts ` | ` array ` of (` string `) | Yes | What each text of its symbol says here, in piece order: each field read for its sheet, each prompt its answer. |  |
| ` candidates ` | ` array ` of ([` CandidateResult `](#output-json-schema-type-candidateresult)) | No |  |  |
| ` fields ` | ` array ` of ([` FieldResult `](#output-json-schema-type-fieldresult)) | No | Each field its texts read, in order, as it reads them now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` point ` | ` array \| null ` | No | Where its leader ends, in the design's frame. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` warnings ` | ` array ` of (` string `) | No | What to know about it: a view edited since to leave out what its leader points at. |  |
| ` why ` | ` string \| null ` | No | Why it is lost. |  |


### Structure: ` candidates `

- ` Array item ` — [` CandidateResult `](#output-json-schema-type-candidateresult)

### Structure: ` fields `

- ` Array item ` — [` FieldResult `](#output-json-schema-type-fieldresult)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` point `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` texts `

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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A placement as the model has it now, as `drawing.note.inspect` gives a note.",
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
    "fields": {
      "description": "Each field its texts read, in order, as it reads them now.",
      "items": {
        "$ref": "#/$defs/FieldResult"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "placement": {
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
    "record": {
      "description": "The record, as the drawing saves it (its angle in radians)."
    },
    "status": {
      "description": "`ok`, `ambiguous`, `suppressed` or `lost`. A placement that points at nothing is always `ok`.",
      "type": "string"
    },
    "texts": {
      "description": "What each text of its symbol says here, in piece order: each field read for its sheet, each\nprompt its answer.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warnings": {
      "description": "What to know about it: a view edited since to leave out what its leader points at.",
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
    "placement",
    "record",
    "status",
    "exact",
    "texts"
  ],
  "title": "PlacedInspectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
placement: its id → {placement, record (its angle in radians), status: ok, ambiguous, suppressed or lost, why?, point?: where its leader ends, in the design's frame, exact, candidates?: [{edge: {body, index}}], texts: what each text of its symbol says here, in piece order, its fields read for its sheet and its prompts answered, fields?: [{source, key, state: shown, empty, lost or unknown, value?, why?}], warnings?: its view edited since to leave out the part its leader points at}. A lost reference keeps it in place, without a leader. Read-only; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.symbol.placed.inspect",
  "label": "Inspect Placed Symbol",
  "panel": "",
  "params": "placement: its id → {placement, record (its angle in radians), status: ok, ambiguous, suppressed or lost, why?, point?: where its leader ends, in the design's frame, exact, candidates?: [{edge: {body, index}}], texts: what each text of its symbol says here, in piece order, its fields read for its sheet and its prompts answered, fields?: [{source, key, state: shown, empty, lost or unknown, value?, why?}], warnings?: its view edited since to leave out the part its leader points at}. A lost reference keeps it in place, without a leader. Read-only; no model is evaluated.",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
