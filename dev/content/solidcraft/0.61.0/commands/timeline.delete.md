{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "timeline.delete",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/timeline.delete.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/timeline.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/timeline.delete.json)

## Input JSON Schema

Delete features, and the timeline folders given with their features, joints and nested folders, as one undo step. A sketch takes the features built on it with it. An inserted file's Import, or a linked design's, that is still in the component it made takes that component with it: its features, placements and joints. Moved into another component, it goes alone. Later features that fail without a deleted one stay and are named in \`failing\`. Give at least one of \`feature\`, \`features\` and \`groups\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | No | One feature, by id or name. \`null\` is refused. |  |
| ` features ` | [` FeatureKeys `](#input-json-schema-type-featurekeys) \| ` null ` | No | Features, by name or id: one name, or a list. \`null\` is read as absent. |  |
| ` groups ` | [` FolderIds `](#input-json-schema-type-folderids) | No | Timeline folders, by id. Each goes with all its features, joints and nested folders. |  |


### Structure: ` features `

- ` anyOf 1 ` — [` FeatureKeys `](#input-json-schema-type-featurekeys)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FeatureKeys

` string ` \| ` array ` of (` integer \| string `)

One feature name, or a list of feature names and ids.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` integer \| string `): maxItems: ` 10000 `
    - ` Array item ` — ` integer \| string `: minimum: ` 0 `

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


#### Input JSON Schema type FolderIds

` array ` of (` integer `)

Timeline folder ids. maxItems: ` 10000 `

- ` Array item ` — ` integer `: minimum: ` 0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "FeatureKeys": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "minimum": 0,
            "type": [
              "integer",
              "string"
            ]
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "One feature name, or a list of feature names and ids."
    },
    "FeatureRef": {
      "description": "A feature by id (a whole number) or by name.",
      "minimum": 0,
      "type": [
        "integer",
        "string"
      ]
    },
    "FolderIds": {
      "description": "Timeline folder ids.",
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 10000,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "feature"
      ]
    },
    {
      "required": [
        "features"
      ]
    },
    {
      "required": [
        "groups"
      ]
    }
  ],
  "description": "Delete features, and the timeline folders given with their features, joints and nested\nfolders, as one undo step. A sketch takes the features built on\nit with it. An inserted file's Import, or a linked design's, that is still in the component\nit made takes that component with it: its features, placements and joints. Moved into another\ncomponent, it goes alone. Later\nfeatures that fail without a deleted one stay and are named in `failing`. Give at least one of\n`feature`, `features` and `groups`.",
  "properties": {
    "feature": {
      "$ref": "#/$defs/FeatureRef",
      "description": "One feature, by id or name. `null` is refused."
    },
    "features": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureKeys"
        },
        {
          "type": "null"
        }
      ],
      "description": "Features, by name or id: one name, or a list. `null` is read as absent."
    },
    "groups": {
      "$ref": "#/$defs/FolderIds",
      "description": "Timeline folders, by id. Each goes with all its features, joints and nested folders."
    }
  },
  "title": "TimelineDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` array ` of (` integer `) | Yes | The features deleted, by id: those asked for, those that went with them and the features of the folders. |  |
| ` failing ` | ` array \| null ` | No | Later features that worked before and fail now. Absent when there are none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` groups ` | ` array \| null ` | No | The folders deleted, by id, nested ones included. Absent when there are none. |  |
| ` joints ` | ` array \| null ` | No | The joints deleted with the folders, by id. Absent when there are none. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` deleted `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` failing `

- ` Array item ` — [` FailingFeature `](#output-json-schema-type-failingfeature)

### Structure: ` groups `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` joints `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FailingFeature

` object `

A feature that worked before a change and now fails to build.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FailingFeature": {
      "description": "A feature that worked before a change and now fails to build.",
      "properties": {
        "error": {
          "description": "Why it fails.",
          "type": "string"
        },
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "error"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.delete` returns.",
  "properties": {
    "deleted": {
      "description": "The features deleted, by id: those asked for, those that went with them and the features\nof the folders.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "failing": {
      "description": "Later features that worked before and fail now. Absent when there are none.",
      "items": {
        "$ref": "#/$defs/FailingFeature"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "groups": {
      "description": "The folders deleted, by id, nested ones included. Absent when there are none.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "joints": {
      "description": "The joints deleted with the folders, by id. Absent when there are none.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "deleted"
  ],
  "title": "TimelineDeleteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name | features: [id|name] | groups: [timeline folder ids] (a folder goes with all its features, joints and nested folders; one undo step; a sketch takes its dependent features with it) → deleted: [feature ids]; joints?: [joint ids]; groups?: [folder ids deleted]; failing?: [{feature, error}] (later features that worked and now fail)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "timeline.delete",
  "label": "Delete",
  "panel": "MODIFY",
  "params": "feature: id|name | features: [id|name] | groups: [timeline folder ids] (a folder goes with all its features, joints and nested folders; one undo step; a sketch takes its dependent features with it) → deleted: [feature ids]; joints?: [joint ids]; groups?: [folder ids deleted]; failing?: [{feature, error}] (later features that worked and now fail)",
  "shortcut": "Delete",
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
| 0.61.0 (current) | unchanged | input: modified |
| [0.57.0](../../0.57.0/commands/timeline.delete.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/timeline.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/timeline.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/timeline.delete.md) | unchanged | output: modified |
| [0.52.0](../../0.52.0/commands/timeline.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/timeline.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/timeline.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/timeline.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/timeline.delete.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/timeline.delete.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/timeline.delete.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
