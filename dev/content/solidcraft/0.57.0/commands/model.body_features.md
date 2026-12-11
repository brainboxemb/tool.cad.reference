{
  "referenceBackend": "solidcraft",
  "referenceCategory": "model",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "model.body_features",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/model.body_features.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/model.body_features.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/model.body_features.json)

## Input JSON Schema

List the timeline features that built each body (#11945).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string \| null ` | No | One body, by name (a placed copy's name means the body it shows); every body when left out. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the timeline features that built each body (#11945).",
  "properties": {
    "body": {
      "default": null,
      "description": "One body, by name (a placed copy's name means the body it shows); every body when left out.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "BodyFeaturesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`model.body\_features\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of ([` BodyFeatures `](#output-json-schema-type-bodyfeatures)) | Yes | The bodies, in the model's order (the one asked for alone). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — [` BodyFeatures `](#output-json-schema-type-bodyfeatures)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type BodyFeature

` object `

A timeline feature.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name in the timeline. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type BodyFeatures

` object `

A body and the features that built it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` features ` | ` array ` of ([` BodyFeature `](#output-json-schema-type-bodyfeature)) | Yes | In timeline order: the feature that created it, every later one that changed its geometry, and those of the bodies consumed into it (a Combine's tools, a body joined in). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BodyFeature": {
      "description": "A timeline feature.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The feature's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name in the timeline.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    },
    "BodyFeatures": {
      "description": "A body and the features that built it.",
      "properties": {
        "body": {
          "description": "The body's name.",
          "type": "string"
        },
        "features": {
          "description": "In timeline order: the feature that created it, every later one that changed its\ngeometry, and those of the bodies consumed into it (a Combine's tools, a body joined in).",
          "items": {
            "$ref": "#/$defs/BodyFeature"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "body",
        "features"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `model.body_features` returns.",
  "properties": {
    "bodies": {
      "description": "The bodies, in the model's order (the one asked for alone).",
      "items": {
        "$ref": "#/$defs/BodyFeatures"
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
    }
  },
  "required": [
    "bodies"
  ],
  "title": "ModelBodyFeatures",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?: name (a placed copy's name means the body it shows; default every body) → bodies: [{body, features: [{id, name}]}], in timeline order the feature that created each body, every later one that changed it, and those of bodies consumed into it. Read-only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "model.body_features",
  "label": "List Body Features",
  "panel": "",
  "params": "body?: name (a placed copy's name means the body it shows; default every body) → bodies: [{body, features: [{id, name}]}], in timeline order the feature that created each body, every later one that changed it, and those of bodies consumed into it. Read-only",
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
| [0.61.0](../../0.61.0/commands/model.body_features.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/model.body_features.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/model.body_features.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/model.body_features.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/model.body_features.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/model.body_features.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/model.body_features.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/model.body_features.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/model.body_features.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/model.body_features.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/model.body_features.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
