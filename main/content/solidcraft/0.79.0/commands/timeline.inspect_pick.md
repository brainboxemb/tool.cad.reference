{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "timeline.inspect_pick",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/timeline.inspect_pick.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/timeline.inspect_pick.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/timeline.inspect_pick.json)

Inspect Pick at Checkpoint

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` checkpoint ` | [` CheckpointId `](#input-json-schema-type-checkpointid) | Yes |  |  |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | Yes |  |  |
| ` index ` | ` integer ` | Yes | Zero-based position in the saved edges or faces. | minimum: ` 0 `; format: ` "uint" ` |
| ` outline ` | ` boolean ` | No | Also return display lines for the two input bodies. | default: ` false ` |
| ` path ` | ` array ` of (` integer `) | No | Occurrence ids from the root. Required for a repeated component. |  |


### Structure: ` path `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Referenced types

#### Input JSON Schema type CheckpointId

` integer `

A checkpoint's id, from edit.checkpoint. minimum: ` 0 `


#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "CheckpointId": {
      "description": "A checkpoint's id, from edit.checkpoint.",
      "minimum": 0,
      "type": "integer"
    },
    "FeatureRef": {
      "description": "A feature by id (a whole number) or by name.",
      "minimum": 0,
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "checkpoint": {
      "$ref": "#/$defs/CheckpointId"
    },
    "feature": {
      "$ref": "#/$defs/FeatureRef"
    },
    "index": {
      "description": "Zero-based position in the saved edges or faces.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "outline": {
      "default": false,
      "description": "Also return display lines for the two input bodies.",
      "type": "boolean"
    },
    "path": {
      "description": "Occurrence ids from the root. Required for a repeated component.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "feature",
    "index",
    "checkpoint"
  ],
  "title": "InspectPickParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` checkpoint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` component ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` feature ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` input ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` path ` | ` array ` of (` integer `) | Yes |  |  |
| ` point_mm ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` source_feature ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` topology_index ` | ` integer ` | Yes | Index on the checkpoint input only, never on today's solid. | minimum: ` 0 `; format: ` "uint" ` |
| ` before ` | ` array ` of ([` PickLine `](#output-json-schema-type-pickline)) | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` now ` | ` array ` of ([` PickLine `](#output-json-schema-type-pickline)) | No |  |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` before `

- ` Array item ` — [` PickLine `](#output-json-schema-type-pickline)

### Structure: ` now `

- ` Array item ` — [` PickLine `](#output-json-schema-type-pickline)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` path `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` point_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Output JSON Schema type PickLine

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` picked ` | ` boolean ` | Yes |  |  |
| ` points ` | ` array ` of (` array ` of (` number `)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "PickLine": {
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "picked": {
          "type": "boolean"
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
          "type": "array"
        }
      },
      "required": [
        "picked",
        "points"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "before": {
      "items": {
        "$ref": "#/$defs/PickLine"
      },
      "type": "array"
    },
    "body": {
      "type": "string"
    },
    "checkpoint": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "component": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "feature": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "index": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "input": {
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "now": {
      "items": {
        "$ref": "#/$defs/PickLine"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "point_mm": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "source_feature": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "topology_index": {
      "description": "Index on the checkpoint input only, never on today's solid.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "checkpoint",
    "feature",
    "input",
    "index",
    "name",
    "component",
    "path",
    "body",
    "source_feature",
    "topology_index",
    "point_mm"
  ],
  "title": "PickEvidence",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name, index: zero-based pick, checkpoint: user checkpoint id, path?: occurrence ids from the root, outline?: include both input outlines → saved reference, source body and checkpoint point in world mm
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "timeline.inspect_pick",
  "label": "Inspect Pick at Checkpoint",
  "panel": "",
  "params": "feature: id|name, index: zero-based pick, checkpoint: user checkpoint id, path?: occurrence ids from the root, outline?: include both input outlines → saved reference, source body and checkpoint point in world mm",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
