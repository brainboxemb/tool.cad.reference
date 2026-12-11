{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.ground_shadow",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.ground_shadow.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.ground_shadow.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.ground_shadow.json)

## Input JSON Schema

Select a ground-shadow style, or retain the existing on/off/toggle request.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` mode ` | [` GroundShadowMode `](#input-json-schema-type-groundshadowmode) | No | A style choice is used instead of the legacy visibility flag. |  |
| ` on ` | ` boolean ` | No | True shows the stored style, false hides it; omitted toggles visibility. |  |


### Referenced types

#### Input JSON Schema type GroundShadowMode

` string `

enum: ` ["off", "ellipse", "projected"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "GroundShadowMode": {
      "enum": [
        "off",
        "ellipse",
        "projected"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Select a ground-shadow style, or retain the existing on/off/toggle request.",
  "properties": {
    "mode": {
      "$ref": "#/$defs/GroundShadowMode",
      "description": "A style choice is used instead of the legacy visibility flag."
    },
    "on": {
      "description": "True shows the stored style, false hides it; omitted toggles visibility.",
      "type": "boolean"
    }
  },
  "title": "GroundShadowParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` mode ` | [` GroundShadowMode `](#output-json-schema-type-groundshadowmode) \| ` null ` | No |  |  |
| ` on ` | ` boolean \| null ` | No |  |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` mode `

- ` anyOf 1 ` — [` GroundShadowMode `](#output-json-schema-type-groundshadowmode)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type GroundShadowMode

` string `

enum: ` ["off", "ellipse", "projected"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "GroundShadowMode": {
      "enum": [
        "off",
        "ellipse",
        "projected"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "mode": {
      "anyOf": [
        {
          "$ref": "#/$defs/GroundShadowMode"
        },
        {
          "type": "null"
        }
      ]
    },
    "on": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "GroundShadowReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
mode: off|ellipse|projected; or on?: bool (omitted: toggle) → mode? or on?; display only, independent of ambient occlusion
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "style",
  "id": "view.ground_shadow",
  "label": "Ground Shadow",
  "panel": "",
  "params": "mode: off|ellipse|projected; or on?: bool (omitted: toggle) → mode? or on?; display only, independent of ambient occlusion",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/view.ground_shadow.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.ground_shadow.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.ground_shadow.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.ground_shadow.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.ground_shadow.md) | metadata changed | input: modified, output: modified |
| [0.50.0](../../0.50.0/commands/view.ground_shadow.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.ground_shadow.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.ground_shadow.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.ground_shadow.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.ground_shadow.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.ground_shadow.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
