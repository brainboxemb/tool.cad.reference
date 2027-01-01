{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "timeline.dependents",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/timeline.dependents.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/timeline.dependents.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/timeline.dependents.json)

## Input JSON Schema

What would go with a feature, or with several deleted together, and which later features would fail without them. Nothing is changed. Give \`feature\`, \`features\` or both.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | No | The feature, by id or name. |  |
| ` features ` | [` FeatureKeys `](#input-json-schema-type-featurekeys) \| ` null ` | No | Features checked as one delete, by name or id: one name, or a list. \`null\` is read as absent. |  |
| ` to_marker ` | ` boolean \| null ` | No | With the history rolled back, check only the features before the marker: the ones after it are not built, and \`unchecked\` names them. Default: false, the whole history is checked. | default: ` null ` |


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
    }
  ],
  "description": "What would go with a feature, or with several deleted together, and which later features would\nfail without them. Nothing is changed. Give `feature`, `features` or both.",
  "properties": {
    "feature": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The feature, by id or name."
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
      "description": "Features checked as one delete, by name or id: one name, or a list. `null` is read as\nabsent."
    },
    "to_marker": {
      "default": null,
      "description": "With the history rolled back, check only the features before the marker: the ones after it\nare not built, and `unchecked` names them. Default: false, the whole history is checked.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "TimelineDependentsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.dependents\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted_with_it ` | ` array ` of (` string `) | Yes | The names of the other features that deleting it, or them, would delete too. |  |
| ` would_fail ` | ` array ` of (` string `) | Yes | The names of the features that work now and would fail without it, or them. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` lost_canvases ` | ` array ` of (` string `) | No | The names of the canvases that take their size and place from a sketch that would go. They stay in the design, at the size and place set by hand. Left out when none. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` unchecked ` | ` array ` of (` string `) | No | The features after the marker that \`to\_marker\` left unchecked. Left out when none. |  |


### Structure: ` deleted_with_it `

- ` Array item ` — ` string `

### Structure: ` lost_canvases `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` unchecked `

- ` Array item ` — ` string `

### Structure: ` would_fail `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.dependents` returns.",
  "properties": {
    "deleted_with_it": {
      "description": "The names of the other features that deleting it, or them, would delete too.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "lost_canvases": {
      "description": "The names of the canvases that take their size and place from a sketch that would go. They\nstay in the design, at the size and place set by hand. Left out when none.",
      "items": {
        "type": "string"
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
    "unchecked": {
      "description": "The features after the marker that `to_marker` left unchecked. Left out when none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "would_fail": {
      "description": "The names of the features that work now and would fail without it, or them.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "deleted_with_it",
    "would_fail"
  ],
  "title": "TimelineDependentsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name | features: [id|name] (checked as one delete); to_marker?: bool (default false; with the history rolled back, check only the features before the marker) → deleted_with_it, would_fail (features), unchecked (if any: the features after the marker, not checked), lost_canvases (if any: canvases that take their size and place from a sketch that would go)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "graph",
  "id": "timeline.dependents",
  "label": "Feature Dependents",
  "panel": "",
  "params": "feature: id|name | features: [id|name] (checked as one delete); to_marker?: bool (default false; with the history rolled back, check only the features before the marker) → deleted_with_it, would_fail (features), unchecked (if any: the features after the marker, not checked), lost_canvases (if any: canvases that take their size and place from a sketch that would go)",
  "ribbon": [
    {
      "group": "History",
      "in_menu": false,
      "label": "Dependents",
      "tab": "Inspect"
    }
  ],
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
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
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
