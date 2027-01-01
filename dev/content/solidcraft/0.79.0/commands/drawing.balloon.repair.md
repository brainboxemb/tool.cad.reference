{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.balloon.repair",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.balloon.repair.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.balloon.repair.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.balloon.repair.json)

## Input JSON Schema

What \`drawing.balloon.repair\` takes: the balloon, and the edge it points at now (\`\{edge: …\}\`), on the part it numbers.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` balloon ` | [` DrawingBalloonId `](#input-json-schema-type-drawingballoonid) | Yes |  |  |
| ` pick ` | [` DrawingReferencePick `](#input-json-schema-type-drawingreferencepick) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingBalloonId

` string `

A balloon's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type DrawingReferencePick

` object `

What a reference names now: \{edge: an edge\}, \{corner: a corner\} or \{face: a face\}, each as drawing.dimension.add takes it but without path (the reference keeps its own); a candidate inspect lists is one as it stands. A centre annotation is named again by \{centre: \{mark\}, \{line\_end: \{line, end\}\}, \{line\}, \{circle\} or \{radius: \{circle, hole\}\}\}, each by its id.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingBalloonId": {
      "description": "A balloon's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "DrawingReferencePick": {
      "description": "What a reference names now: {edge: an edge}, {corner: a corner} or {face: a face}, each as drawing.dimension.add takes it but without path (the reference keeps its own); a candidate inspect lists is one as it stands. A centre annotation is named again by {centre: {mark}, {line_end: {line, end}}, {line}, {circle} or {radius: {circle, hole}}}, each by its id.",
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.balloon.repair` takes: the balloon, and the edge it points at now (`{edge: …}`), on\nthe part it numbers.",
  "properties": {
    "balloon": {
      "$ref": "#/$defs/DrawingBalloonId"
    },
    "pick": {
      "$ref": "#/$defs/DrawingReferencePick"
    }
  },
  "required": [
    "balloon",
    "pick"
  ],
  "title": "RepairParams",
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
balloon: its id, one that reads lost or ambiguous; pick: {edge}, the edge it points at now, as add takes it but without path (it keeps its own, the part it numbers); an edge candidate inspect lists passes back as it stands → what drawing.balloon.inspect answers for it. Saved by the edge's name; its id, place and parts list stay. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.balloon.repair",
  "label": "Repair Balloon",
  "panel": "",
  "params": "balloon: its id, one that reads lost or ambiguous; pick: {edge}, the edge it points at now, as add takes it but without path (it keeps its own, the part it numbers); an edge candidate inspect lists passes back as it stands → what drawing.balloon.inspect answers for it. Saved by the edge's name; its id, place and parts list stay. One undo step; no model is evaluated.",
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
| 0.75.0 | unchanged | input: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
