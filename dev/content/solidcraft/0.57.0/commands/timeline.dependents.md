{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "timeline.dependents",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/timeline.dependents.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/timeline.dependents.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/timeline.dependents.json)

## Input JSON Schema

What would go with a feature if it were deleted, and which later features would fail without it. Nothing is changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | Yes | The feature, by id or name. |  |


### Referenced types

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


### Exact Input JSON Schema

```json
{
  "$defs": {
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
  "description": "What would go with a feature if it were deleted, and which later features would fail\nwithout it. Nothing is changed.",
  "properties": {
    "feature": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The feature, by id or name."
    }
  },
  "required": [
    "feature"
  ],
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
| ` deleted_with_it ` | ` array ` of (` string `) | Yes | The names of the other features that deleting it would delete too. |  |
| ` would_fail ` | ` array ` of (` string `) | Yes | The names of the features that work now and would fail without it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` deleted_with_it `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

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
      "description": "The names of the other features that deleting it would delete too.",
      "items": {
        "type": "string"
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
    "would_fail": {
      "description": "The names of the features that work now and would fail without it.",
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
feature: id|name → features deleted with it, and features that would fail without it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "graph",
  "id": "timeline.dependents",
  "label": "Feature Dependents",
  "panel": "",
  "params": "feature: id|name → features deleted with it, and features that would fail without it",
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
| [0.61.0](../../0.61.0/commands/timeline.dependents.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/timeline.dependents.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/timeline.dependents.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/timeline.dependents.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/timeline.dependents.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/timeline.dependents.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/timeline.dependents.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/timeline.dependents.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/timeline.dependents.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/timeline.dependents.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/timeline.dependents.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
