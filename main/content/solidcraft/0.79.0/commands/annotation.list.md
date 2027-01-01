{
  "referenceBackend": "solidcraft",
  "referenceCategory": "annotation",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "annotation.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/annotation.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/annotation.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/annotation.list.json)

## Input JSON Schema

What \`annotation.list\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer \| null ` | No |  | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` kind ` | [` KindParam `](#input-json-schema-type-kindparam) \| ` null ` | No | \`frame\`, \`datum\` or \`dimension\`. |  |
| ` plane ` | ` integer \| null ` | No |  | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |


### Structure: ` kind `

- ` anyOf 1 ` — [` KindParam `](#input-json-schema-type-kindparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type KindParam

` string `

An annotation kind. enum: ` ["frame", "datum", "dimension"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "KindParam": {
      "description": "An annotation kind.",
      "enum": [
        "frame",
        "datum",
        "dimension"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `annotation.list` takes.",
  "properties": {
    "component": {
      "default": null,
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "kind": {
      "anyOf": [
        {
          "$ref": "#/$defs/KindParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "`frame`, `datum` or `dimension`."
    },
    "plane": {
      "default": null,
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "ListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`annotation.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` items ` | ` array ` of ([` ItemResult `](#output-json-schema-type-itemresult)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` items `

- ` Array item ` — [` ItemResult `](#output-json-schema-type-itemresult)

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


#### Output JSON Schema type ItemResult

` object `

A frame or a datum, as add, inspect and the list give it.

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
    "ItemResult": {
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
  "description": "What `annotation.list` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "items": {
      "items": {
        "$ref": "#/$defs/ItemResult"
      },
      "type": "array"
    }
  },
  "required": [
    "items"
  ],
  "title": "ListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component?: id; plane?: id; kind?: frame|datum|dimension → items: [{kind, id, plane or sketch, component, record, text, references: [{kind: face|edge, body, name, path}], status, attention, frames}]: every frame, datum and plane dimension, then every dimension of an ordinary sketch that has a tolerance or is exact (sketch: the sketch's id; not with plane given), with the faces and edges it references by persistent name. attention says why one is on no face. Read-only.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "annotation.list",
  "label": "List Annotations",
  "panel": "",
  "params": "component?: id; plane?: id; kind?: frame|datum|dimension → items: [{kind, id, plane or sketch, component, record, text, references: [{kind: face|edge, body, name, path}], status, attention, frames}]: every frame, datum and plane dimension, then every dimension of an ordinary sketch that has a tolerance or is exact (sketch: the sketch's id; not with plane given), with the faces and edges it references by persistent name. attention says why one is on no face. Read-only.",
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | metadata changed | output: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
