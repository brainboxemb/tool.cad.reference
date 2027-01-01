{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.datum.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.datum.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.datum.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.datum.add.json)

## Input JSON Schema

What \`annotation.datum.add\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | The middle of the box's lower side, in mm on the plane. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` controls ` | [` ModelControlsParam `](#input-json-schema-type-modelcontrolsparam) | Yes |  |  |
| ` plane ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` dry_run ` | ` boolean ` | No |  | default: ` false ` |
| ` letters ` | ` string \| null ` | No | One or two capitals without I, O and Q, not used in the component (default: the next free). | default: ` null ` |


### Structure: ` at `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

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

#### Input JSON Schema type ModelControlsParam

` object ` \| ` object ` \| ` object `

What a frame controls, or what a datum feature is, on the model: \`\{face\}\` a face (the leader ends where it is picked), \`\{edge, along?\}\` an edge (the leader ends \`along\` it, 0 to 1 from its start; default its middle), or \`\{dimension\}\` a size dimension on the same plane (its constraint id).

- ` oneOf 1 ` — ` object `
    - ` face ` — [` DrawingDimensionFace `](#input-json-schema-type-drawingdimensionface) (required in this object)
- ` oneOf 2 ` — ` object `
    - ` edge ` — ` object ` (required in this object)
        - ` along ` — ` number \| null `: default: ` null `; format: ` "double" `
        - ` edge ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)
- ` oneOf 3 ` — ` object `
    - ` dimension ` — ` string ` (required in this object)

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
    "ModelControlsParam": {
      "description": "What a frame controls, or what a datum feature is, on the model: `{face}` a face (the leader\nends where it is picked), `{edge, along?}` an edge (the leader ends `along` it, 0 to 1 from its\nstart; default its middle), or `{dimension}` a size dimension on the same plane (its constraint\nid).",
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "face": {
              "$ref": "#/$defs/DrawingDimensionFace"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "edge": {
              "additionalProperties": false,
              "properties": {
                "along": {
                  "default": null,
                  "format": "double",
                  "type": [
                    "number",
                    "null"
                  ]
                },
                "edge": {
                  "$ref": "#/$defs/DrawingDimensionEdge"
                }
              },
              "required": [
                "edge"
              ],
              "type": "object"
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
            "dimension": {
              "type": "string"
            }
          },
          "required": [
            "dimension"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `annotation.datum.add` takes.",
  "properties": {
    "at": {
      "description": "The middle of the box's lower side, in mm on the plane.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "controls": {
      "$ref": "#/$defs/ModelControlsParam"
    },
    "dry_run": {
      "default": false,
      "type": "boolean"
    },
    "letters": {
      "default": null,
      "description": "One or two capitals without I, O and Q, not used in the component (default: the next free).",
      "type": [
        "string",
        "null"
      ]
    },
    "plane": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "plane",
    "controls",
    "at"
  ],
  "title": "DatumAddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A frame or a datum, as add, inspect and the list give it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` id ` | ` not specified ` | Yes | Its id; a dimension's constraint id. |  |
| ` kind ` | ` string ` | Yes | \`frame\`, \`datum\` or \`dimension\`. |  |
| ` record ` | ` not specified ` | Yes | The record as saved. |  |
| ` references ` | ` array ` of ([` ReferenceResult `](#output-json-schema-type-referenceresult)) | Yes | The persistent names of the faces and edges it references, as \`model.faces\` gives them. |  |
| ` status ` | ` string ` | Yes | \`ok\`, \`ambiguous\`, \`suppressed\`, \`failed\` or \`lost\`: lost annotations are kept. |  |
| ` attention ` | ` array ` of (` string `) | No | Why it needs attention: a lost reference, a datum letter no datum has, a grammar the standard or pick refuses, a repeated letter. |  |
| ` dry_run ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` frames ` | ` array ` of (` integer `) | No | A datum's: the frames that name its letters. |  |
| ` inspection ` | [` FlatnessInspection `](#output-json-schema-type-flatnessinspection) \| ` null ` | No |  |  |
| ` plane ` | ` integer \| null ` | No | The annotation plane it is on. | minimum: ` 0 `; format: ` "uint64" ` |
| ` sketch ` | ` integer \| null ` | No | The sketch it is in, for a dimension of an ordinary sketch. | minimum: ` 0 `; format: ` "uint64" ` |
| ` text ` | ` string \| null ` | No | A frame's text (\`⌖ ⌀0.1 Ⓜ \| A \| B \| C\`, its tolerance in mm), a datum's letters, a dimension's value and tolerance (\`Ø12 ±0.05\`, in the design's length unit). |  |


### Structure: ` attention `

- ` Array item ` — ` string `

### Structure: ` frames `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` inspection `

- ` anyOf 1 ` — [` FlatnessInspection `](#output-json-schema-type-flatnessinspection)
- ` anyOf 2 ` — ` null `

### Structure: ` references `

- ` Array item ` — [` ReferenceResult `](#output-json-schema-type-referenceresult)

### Referenced types

#### Output JSON Schema type CheckApplicability

` string `

enum: ` ["matches_requirement", "historical"] `


#### Output JSON Schema type FlatnessInspection

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` checks ` | ` array ` of ([` CheckApplicability `](#output-json-schema-type-checkapplicability)) | Yes | In record.checks order. A match compares the requirement, not the condition of a manufactured part. |  |
| ` standard ` | ` string ` | Yes | The component's current standard including its edition. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ReferenceResult

` object `

One face or edge an annotation references.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` kind ` | ` string ` | Yes | \`face\` or \`edge\`. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` path ` | ` array ` of (` integer `) | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CheckApplicability": {
      "enum": [
        "matches_requirement",
        "historical"
      ],
      "type": "string"
    },
    "FlatnessInspection": {
      "properties": {
        "checks": {
          "description": "In record.checks order. A match compares the requirement, not the condition of a manufactured part.",
          "items": {
            "$ref": "#/$defs/CheckApplicability"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "standard": {
          "description": "The component's current standard including its edition.",
          "type": "string"
        }
      },
      "required": [
        "standard",
        "checks"
      ],
      "type": "object"
    },
    "ReferenceResult": {
      "description": "One face or edge an annotation references.",
      "properties": {
        "body": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "description": "`face` or `edge`.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "path": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "kind",
        "body",
        "name"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A frame or a datum, as add, inspect and the list give it.",
  "properties": {
    "attention": {
      "description": "Why it needs attention: a lost reference, a datum letter no datum has, a grammar the standard\nor pick refuses, a repeated letter.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "component": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "dry_run": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "frames": {
      "description": "A datum's: the frames that name its letters.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "id": {
      "description": "Its id; a dimension's constraint id."
    },
    "inspection": {
      "anyOf": [
        {
          "$ref": "#/$defs/FlatnessInspection"
        },
        {
          "type": "null"
        }
      ]
    },
    "kind": {
      "description": "`frame`, `datum` or `dimension`.",
      "type": "string"
    },
    "plane": {
      "description": "The annotation plane it is on.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "record": {
      "description": "The record as saved."
    },
    "references": {
      "description": "The persistent names of the faces and edges it references, as `model.faces` gives them.",
      "items": {
        "$ref": "#/$defs/ReferenceResult"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch it is in, for a dimension of an ordinary sketch.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "status": {
      "description": "`ok`, `ambiguous`, `suppressed`, `failed` or `lost`: lost annotations are kept.",
      "type": "string"
    },
    "text": {
      "description": "A frame's text (`⌖ ⌀0.1 Ⓜ | A | B | C`, its tolerance in mm), a datum's letters, a dimension's\nvalue and tolerance (`Ø12 ±0.05`, in the design's length unit).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "kind",
    "id",
    "component",
    "record",
    "references",
    "status"
  ],
  "title": "ItemResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
plane: id; controls (as annotation.frame.add); at: [x, y] the middle of the box's lower side, mm on the plane; letters?: one or two capitals without I, O and Q, not used in the component (default: the next free letter); dry_run? → the datum feature. One undo step.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "drawing_datum",
  "id": "annotation.datum.add",
  "label": "Add Model Datum Feature",
  "panel": "INSPECT",
  "params": "plane: id; controls (as annotation.frame.add); at: [x, y] the middle of the box's lower side, mm on the plane; letters?: one or two capitals without I, O and Q, not used in the component (default: the next free letter); dry_run? → the datum feature. One undo step.",
  "ribbon": [
    {
      "group": "Gd&t",
      "in_menu": false,
      "label": "Datum",
      "tab": "Annotate"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | output: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
