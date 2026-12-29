{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "solid.convert_blend",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/solid.convert_blend.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/solid.convert_blend.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/solid.convert_blend.json)

## Input JSON Schema

Convert a Fillet feature to a Chamfer, or a Chamfer feature to a Fillet, in place on the timeline (#31985). Keeps the feature's position, id, name, edges, body, \`tangent\_chain\`, and size expression(s). Features that do not map one-to-one are refused with the reason.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | Yes | The Fillet or Chamfer feature, by id or name. |  |
| ` target ` | [` BlendTarget `](#input-json-schema-type-blendtarget) \| ` null ` | No | Target blend type (\`fillet\` or \`chamfer\`). When omitted, converts to the opposite type. | default: ` null ` |


### Structure: ` target `

- ` anyOf 1 ` — [` BlendTarget `](#input-json-schema-type-blendtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type BlendTarget

` string `

Target blend type for \`solid.convert\_blend\`. enum: ` ["fillet", "chamfer"] `


#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "BlendTarget": {
      "description": "Target blend type for `solid.convert_blend`.",
      "enum": [
        "fillet",
        "chamfer"
      ],
      "type": "string"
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
  "description": "Convert a Fillet feature to a Chamfer, or a Chamfer feature to a Fillet, in place on the\ntimeline (#31985). Keeps the feature's position, id, name, edges, body, `tangent_chain`, and\nsize expression(s). Features that do not map one-to-one are refused with the reason.",
  "properties": {
    "feature": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The Fillet or Chamfer feature, by id or name."
    },
    "target": {
      "anyOf": [
        {
          "$ref": "#/$defs/BlendTarget"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Target blend type (`fillet` or `chamfer`). When omitted, converts to the opposite type."
    }
  },
  "required": [
    "feature"
  ],
  "title": "ConvertBlendParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`solid.convert\_blend\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes | The converted feature, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` from ` | [` BlendTarget `](#output-json-schema-type-blendtarget) | Yes | The blend type before conversion. |  |
| ` name ` | ` string ` | Yes | The feature's name (unchanged). |  |
| ` recomputed ` | ` integer ` | Yes | How many features were rebuilt. | minimum: ` 0 `; format: ` "uint" ` |
| ` restored ` | ` integer ` | Yes | How many features took an earlier result for the same inputs instead of being rebuilt. | minimum: ` 0 `; format: ` "uint" ` |
| ` to ` | [` BlendTarget `](#output-json-schema-type-blendtarget) | Yes | The blend type after conversion. |  |
| ` failing ` | ` array ` of ([` FailingFeature `](#output-json-schema-type-failingfeature)) | No | Features that worked before the conversion and now fail. Absent when there are none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of (` string `) | No | Non-fatal conversion notices (for example, fillet-only settings dropped on conversion to chamfer). |  |


### Structure: ` failing `

- ` Array item ` — [` FailingFeature `](#output-json-schema-type-failingfeature)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type BlendTarget

` string `

Target blend type for \`solid.convert\_blend\`. enum: ` ["fillet", "chamfer"] `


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
    "BlendTarget": {
      "description": "Target blend type for `solid.convert_blend`.",
      "enum": [
        "fillet",
        "chamfer"
      ],
      "type": "string"
    },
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
  "description": "What `solid.convert_blend` returns.",
  "properties": {
    "failing": {
      "description": "Features that worked before the conversion and now fail. Absent when there are none.",
      "items": {
        "$ref": "#/$defs/FailingFeature"
      },
      "type": "array"
    },
    "feature": {
      "description": "The converted feature, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "from": {
      "$ref": "#/$defs/BlendTarget",
      "description": "The blend type before conversion."
    },
    "name": {
      "description": "The feature's name (unchanged).",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "recomputed": {
      "description": "How many features were rebuilt.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "restored": {
      "description": "How many features took an earlier result for the same inputs instead of being rebuilt.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "to": {
      "$ref": "#/$defs/BlendTarget",
      "description": "The blend type after conversion."
    },
    "warnings": {
      "description": "Non-fatal conversion notices (for example, fillet-only settings dropped on conversion to chamfer).",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "feature",
    "name",
    "from",
    "to",
    "recomputed",
    "restored"
  ],
  "title": "ConvertBlendResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name, target?: fillet|chamfer (default: the opposite blend type) → feature, name, from, to, recomputed, restored, failing?: converts a Fillet to a Chamfer or a Chamfer to a Fillet in place on the timeline, keeping its position, id, name, edges, body, tangent_chain and size expression(s); refuses features that do not map one-to-one
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "fillet",
  "id": "solid.convert_blend",
  "label": "Convert Fillet / Chamfer",
  "panel": "",
  "params": "feature: id|name, target?: fillet|chamfer (default: the opposite blend type) → feature, name, from, to, recomputed, restored, failing?: converts a Fillet to a Chamfer or a Chamfer to a Fillet in place on the timeline, keeping its position, id, name, edges, body, tangent_chain and size expression(s); refuses features that do not map one-to-one",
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
| 0.77.0 (current) | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
