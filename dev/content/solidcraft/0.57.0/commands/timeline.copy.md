{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "timeline.copy",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/timeline.copy.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/timeline.copy.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/timeline.copy.json)

## Input JSON Schema

Copy features to the session's clipboard, and a snapshot of them for pasting into another design. The features stay where they are; the clipboard replaces what was copied before. Not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` features ` | [` FeatureKeys `](#input-json-schema-type-featurekeys) | Yes | The features to copy, by name or id: one name, or 1 to 1000 names and ids. Pasted in timeline order whatever the order given. |  |


### Referenced types

#### Input JSON Schema type FeatureKeys

` string ` \| ` array ` of (` string ` \| ` integer `)

Features by name or id: one name, or a list of names and ids in any mix.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string ` \| ` integer `): minItems: ` 1 `; maxItems: ` 1000 `
    - ` Array item ` — ` string ` \| ` integer `
        - ` anyOf 1 ` — ` string `
        - ` anyOf 2 ` — ` integer `: minimum: ` 0 `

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
            "anyOf": [
              {
                "type": "string"
              },
              {
                "minimum": 0,
                "type": "integer"
              }
            ]
          },
          "maxItems": 1000,
          "minItems": 1,
          "type": "array"
        }
      ],
      "description": "Features by name or id: one name, or a list of names and ids in any mix."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copy features to the session's clipboard, and a snapshot of them for pasting into another\ndesign. The features stay where they are; the clipboard replaces what was copied before. Not an\nundo step.",
  "properties": {
    "features": {
      "$ref": "#/$defs/FeatureKeys",
      "description": "The features to copy, by name or id: one name, or 1 to 1000 names and ids. Pasted in\ntimeline order whatever the order given."
    }
  },
  "required": [
    "features"
  ],
  "title": "CopyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.copy\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` copied ` | ` array ` of (` string `) | Yes | The names of the features copied, in timeline order. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` copied `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.copy` returns.",
  "properties": {
    "copied": {
      "description": "The names of the features copied, in timeline order.",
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
    }
  },
  "required": [
    "copied"
  ],
  "title": "CopyResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
features: [ids or names] (in timeline order on paste)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "copy",
  "id": "timeline.copy",
  "label": "Copy Features",
  "panel": "",
  "params": "features: [ids or names] (in timeline order on paste)",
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
| [0.61.0](../../0.61.0/commands/timeline.copy.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/timeline.copy.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/timeline.copy.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/timeline.copy.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/timeline.copy.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/timeline.copy.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/timeline.copy.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/timeline.copy.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/timeline.copy.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/timeline.copy.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/timeline.copy.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
