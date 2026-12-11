{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.52.0",
  "title": "drawing.auto_center_mark.exclude",
  "type": "reference",
  "url": "/solidcraft/0.52.0/commands/drawing.auto_center_mark.exclude.html"
}

[Registry JSON](../../../../solidcraft/0.52.0/commands/drawing.auto_center_mark.exclude.json) · [Exact engine.describe JSON](../../../../solidcraft/0.52.0/describe/drawing.auto_center_mark.exclude.json)

Exclude Automatic Center Mark

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` edge ` | [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) | Yes |  |  |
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

A view's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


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
      "description": "A view's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "edge": {
      "$ref": "#/$defs/DrawingDimensionEdge"
    },
    "view": {
      "$ref": "#/$defs/DrawingViewId"
    }
  },
  "required": [
    "view",
    "edge"
  ],
  "title": "ExcludeParams",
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
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` reason ` | ` string \| null ` | No | Why automatic marks cannot be scanned from the model as it is now, while the rule is on. A deferred drawing's sheet may still show its last marks until \`drawing.update\`. |  |


### Structure: ` exclusions `

- ` Array item ` — [` ExclusionResult `](#output-json-schema-type-exclusionresult)

### Structure: ` param_warnings `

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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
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
view: id; edge: model edge pick with optional occurrence path. Refused on a view that draws another configuration or position. One undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "delete",
  "id": "drawing.auto_center_mark.exclude",
  "label": "Exclude Automatic Center Mark",
  "panel": "",
  "params": "view: id; edge: model edge pick with optional occurrence path. Refused on a view that draws another configuration or position. One undo step.",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/drawing.auto_center_mark.exclude.md) | metadata changed | unchanged |
| [0.57.0](../../0.57.0/commands/drawing.auto_center_mark.exclude.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/drawing.auto_center_mark.exclude.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.auto_center_mark.exclude.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.auto_center_mark.exclude.md) | unchanged | unchanged |
| 0.52.0 (current) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.auto_center_mark.exclude.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
