{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "inspect.parameter_sweep",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/inspect.parameter_sweep.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/inspect.parameter_sweep.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/inspect.parameter_sweep.json)

## Input JSON Schema

Rebuild the design in a copy at each value of a parameter and report what fails, turns over or loses its reference there, against the design as it is. The design itself isn't changed. Give \`values\`, or \`from\` and \`to\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` parameter ` | ` string ` | Yes | The parameter, by name, as \`parameters.list\` lists it. |  |
| ` from ` | ` number ` | No | The first value of an even sweep (used only with \`to\`). | minimum: ` -1000000000.0 `; maximum: ` 1000000000.0 ` |
| ` steps ` | ` number \| null ` | No | With \`from\` and \`to\`: how many steps between them (default 10), so \`steps + 1\` values. | default: ` null `; minimum: ` 1 `; maximum: ` 199 ` |
| ` to ` | ` number ` | No | The last value of an even sweep (used only with \`from\`). | minimum: ` -1000000000.0 `; maximum: ` 1000000000.0 ` |
| ` values ` | ` array ` of (` number ` \| ` string `) | No | The values to sweep, each a number or an expression (at most 1000 bytes, not blank), set as the parameter's expression in turn. | minItems: ` 1 `; maxItems: ` 200 ` |


### Structure: ` values `

- ` Array item ` — ` number ` \| ` string `
    - ` anyOf 1 ` — ` number `
    - ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 1000 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rebuild the design in a copy at each value of a parameter and report what fails, turns over\nor loses its reference there, against the design as it is. The design itself isn't changed.\nGive `values`, or `from` and `to`.",
  "properties": {
    "from": {
      "description": "The first value of an even sweep (used only with `to`).",
      "maximum": 1000000000.0,
      "minimum": -1000000000.0,
      "type": "number"
    },
    "parameter": {
      "description": "The parameter, by name, as `parameters.list` lists it.",
      "type": "string"
    },
    "steps": {
      "default": null,
      "description": "With `from` and `to`: how many steps between them (default 10), so `steps + 1` values.",
      "maximum": 199,
      "minimum": 1,
      "multipleOf": 1,
      "type": [
        "number",
        "null"
      ]
    },
    "to": {
      "description": "The last value of an even sweep (used only with `from`).",
      "maximum": 1000000000.0,
      "minimum": -1000000000.0,
      "type": "number"
    },
    "values": {
      "description": "The values to sweep, each a number or an expression (at most 1000 bytes, not blank), set as the parameter's expression in turn.",
      "items": {
        "anyOf": [
          {
            "type": "number"
          },
          {
            "maxLength": 1000,
            "minLength": 1,
            "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
            "type": "string"
          }
        ]
      },
      "maxItems": 200,
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "parameter"
  ],
  "title": "ParameterSweepParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.parameter\_sweep\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` parameter ` | ` string ` | Yes | The parameter swept. |  |
| ` results ` | ` array ` of ([` SweepResult `](#output-json-schema-type-sweepresult)) | Yes | One result per value, in order. |  |
| ` summary ` | [` SweepSummary `](#output-json-schema-type-sweepsummary) | Yes | How many values show each kind of change. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` results `

- ` Array item ` — [` SweepResult `](#output-json-schema-type-sweepresult)

### Referenced types

#### Output JSON Schema type FeatureFailed

` object `

A feature that fails at this value.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes |  |  |
| ` feature ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FeatureWarned

` object `

A feature that warns at this value.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` warning ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointFlipped

` object `

A joint origin whose z axis turned over.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` degrees ` | ` number ` | Yes | How far it turned, to 0.1°. | format: ` "double" ` |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` origin ` | [` JointSide `](#output-json-schema-type-jointside) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointLost

` object `

A joint that loses an origin (\`origin\`), or that the joint solve can no longer apply (no \`origin\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` why ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` origin ` | [` JointSide `](#output-json-schema-type-jointside) \| ` null ` | No |  |  |


#### Output JSON Schema type JointSide

` string `

Which origin of a joint. enum: ` ["a", "b"] `


#### Output JSON Schema type SketchFailed

` object `

A sketch whose solve fails or folds at this value.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` failing ` | ` array ` of (` string `) | Yes | The constraints its solve can't meet. |  |
| ` folded ` | ` array ` of (` string `) | Yes | The constraints it meets only by flipping a triangle's turn or an offset's side. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` sketch ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SketchFlipped

` object `

A sketch whose plane turned over.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` degrees ` | ` number ` | Yes | How far its normal turned, to 0.1°. | format: ` "double" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` sketch ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SweepResult

` object `

The design at one value: what changed against the design as it is, or why the parameter takes no such value.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` ms ` | ` number ` | Yes | How long the rebuild took (ms). | format: ` "double" ` |
| ` ok ` | ` boolean ` | Yes | Whether nothing failed, was lost or turned over at this value. |  |
| ` value ` | ` number ` \| ` string ` | Yes | The value: the number or expression given, or the number an even sweep reached. |  |
| ` error ` | ` string \| null ` | No | Why the parameter takes no such value; then there are no changes. |  |
| ` failed ` | ` array ` of ([` FeatureFailed `](#output-json-schema-type-featurefailed)) | No | Features that build now and fail at this value. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` joints_flipped ` | ` array ` of ([` JointFlipped `](#output-json-schema-type-jointflipped)) | No | Joints with an origin whose z axis turned more than 90° on its own part. |  |
| ` joints_lost ` | ` array ` of ([` JointLost `](#output-json-schema-type-jointlost)) | No | Joints that lose an origin, or that the joint solve can no longer apply. |  |
| ` sketches_failed ` | ` array ` of ([` SketchFailed `](#output-json-schema-type-sketchfailed)) | No | Sketches whose solve fails, or keeps a triangle's turn or an offset's side only by flipping it, where it doesn't now. |  |
| ` sketches_flipped ` | ` array ` of ([` SketchFlipped `](#output-json-schema-type-sketchflipped)) | No | Sketches whose plane's normal turned more than 90°. |  |
| ` warned ` | ` array ` of ([` FeatureWarned `](#output-json-schema-type-featurewarned)) | No | Features that warn at this value, with a warning they don't have now. |  |


#### Output JSON Schema type SweepSummary

` object `

How many values show each kind of change.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` failed ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` joints_flipped ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` joints_lost ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` ok ` | ` integer ` | Yes | How many were ok. | minimum: ` 0 `; format: ` "uint" ` |
| ` sketches_failed ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` sketches_flipped ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` slowest_ms ` | ` number ` | Yes | The slowest rebuild (ms). | format: ` "double" ` |
| ` values ` | ` integer ` | Yes | How many values were swept. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FeatureFailed": {
      "description": "A feature that fails at this value.",
      "properties": {
        "error": {
          "type": "string"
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
        "name": {
          "type": "string"
        }
      },
      "required": [
        "feature",
        "name",
        "error"
      ],
      "type": "object"
    },
    "FeatureWarned": {
      "description": "A feature that warns at this value.",
      "properties": {
        "feature": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "warning": {
          "type": "string"
        }
      },
      "required": [
        "feature",
        "name",
        "warning"
      ],
      "type": "object"
    },
    "JointFlipped": {
      "description": "A joint origin whose z axis turned over.",
      "properties": {
        "degrees": {
          "description": "How far it turned, to 0.1°.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "origin": {
          "$ref": "#/$defs/JointSide"
        }
      },
      "required": [
        "joint",
        "name",
        "origin",
        "degrees"
      ],
      "type": "object"
    },
    "JointLost": {
      "description": "A joint that loses an origin (`origin`), or that the joint solve can no longer apply (no\n`origin`).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "origin": {
          "anyOf": [
            {
              "$ref": "#/$defs/JointSide"
            },
            {
              "type": "null"
            }
          ]
        },
        "why": {
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "why"
      ],
      "type": "object"
    },
    "JointSide": {
      "description": "Which origin of a joint.",
      "enum": [
        "a",
        "b"
      ],
      "type": "string"
    },
    "SketchFailed": {
      "description": "A sketch whose solve fails or folds at this value.",
      "properties": {
        "failing": {
          "description": "The constraints its solve can't meet.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "folded": {
          "description": "The constraints it meets only by flipping a triangle's turn or an offset's side.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "name": {
          "type": "string"
        },
        "sketch": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sketch",
        "name",
        "failing",
        "folded"
      ],
      "type": "object"
    },
    "SketchFlipped": {
      "description": "A sketch whose plane turned over.",
      "properties": {
        "degrees": {
          "description": "How far its normal turned, to 0.1°.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "sketch": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sketch",
        "name",
        "degrees"
      ],
      "type": "object"
    },
    "SweepResult": {
      "description": "The design at one value: what changed against the design as it is, or why the parameter\ntakes no such value.",
      "properties": {
        "error": {
          "description": "Why the parameter takes no such value; then there are no changes.",
          "type": [
            "string",
            "null"
          ]
        },
        "failed": {
          "description": "Features that build now and fail at this value.",
          "items": {
            "$ref": "#/$defs/FeatureFailed"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joints_flipped": {
          "description": "Joints with an origin whose z axis turned more than 90° on its own part.",
          "items": {
            "$ref": "#/$defs/JointFlipped"
          },
          "type": "array"
        },
        "joints_lost": {
          "description": "Joints that lose an origin, or that the joint solve can no longer apply.",
          "items": {
            "$ref": "#/$defs/JointLost"
          },
          "type": "array"
        },
        "ms": {
          "description": "How long the rebuild took (ms).",
          "format": "double",
          "type": "number"
        },
        "ok": {
          "description": "Whether nothing failed, was lost or turned over at this value.",
          "type": "boolean"
        },
        "sketches_failed": {
          "description": "Sketches whose solve fails, or keeps a triangle's turn or an offset's side only by\nflipping it, where it doesn't now.",
          "items": {
            "$ref": "#/$defs/SketchFailed"
          },
          "type": "array"
        },
        "sketches_flipped": {
          "description": "Sketches whose plane's normal turned more than 90°.",
          "items": {
            "$ref": "#/$defs/SketchFlipped"
          },
          "type": "array"
        },
        "value": {
          "anyOf": [
            {
              "type": "number"
            },
            {
              "type": "string"
            }
          ],
          "description": "The value: the number or expression given, or the number an even sweep reached."
        },
        "warned": {
          "description": "Features that warn at this value, with a warning they don't have now.",
          "items": {
            "$ref": "#/$defs/FeatureWarned"
          },
          "type": "array"
        }
      },
      "required": [
        "value",
        "ms",
        "ok"
      ],
      "type": "object"
    },
    "SweepSummary": {
      "description": "How many values show each kind of change.",
      "properties": {
        "failed": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joints_flipped": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "joints_lost": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "ok": {
          "description": "How many were ok.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "sketches_failed": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "sketches_flipped": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "slowest_ms": {
          "description": "The slowest rebuild (ms).",
          "format": "double",
          "type": "number"
        },
        "values": {
          "description": "How many values were swept.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "values",
        "ok",
        "slowest_ms",
        "failed",
        "joints_lost",
        "joints_flipped",
        "sketches_flipped",
        "sketches_failed"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.parameter_sweep` returns.",
  "properties": {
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
    "parameter": {
      "description": "The parameter swept.",
      "type": "string"
    },
    "results": {
      "description": "One result per value, in order.",
      "items": {
        "$ref": "#/$defs/SweepResult"
      },
      "type": "array"
    },
    "summary": {
      "$ref": "#/$defs/SweepSummary",
      "description": "How many values show each kind of change."
    }
  },
  "required": [
    "parameter",
    "results",
    "summary"
  ],
  "title": "ParameterSweep",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
parameter: name; values: [number | expression] (at most 200) | from, to: numbers, steps? (default 10, at most 199: steps + 1 values) → for each value, in a copy of the design (the design itself is not changed): {value, ms (the rebuild), ok, failed: [{feature, name, error}], warned: [{feature, name, warning}] (features that build at the current value and fail or warn at this one), joints_lost: [{joint, name, origin?: a|b, why}], joints_flipped: [{joint, name, origin: a|b, degrees}] (an origin's z turned more than 90° on its own part from where it is now), sketches_flipped: [{sketch, name, degrees}] (the sketch plane's normal turned more than 90°), sketches_failed: [{sketch, name, failing, folded}] (a solve that fails, or keeps a triangle's turn or an offset's side only by flipping it)} (or {value, ms, ok: false, error} where the parameter takes no such value); summary: {values, ok, slowest_ms, failed, joints_lost, joints_flipped, sketches_flipped, sketches_failed} (how many values show each)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "params",
  "id": "inspect.parameter_sweep",
  "label": "Parameter Sweep",
  "panel": "",
  "params": "parameter: name; values: [number | expression] (at most 200) | from, to: numbers, steps? (default 10, at most 199: steps + 1 values) → for each value, in a copy of the design (the design itself is not changed): {value, ms (the rebuild), ok, failed: [{feature, name, error}], warned: [{feature, name, warning}] (features that build at the current value and fail or warn at this one), joints_lost: [{joint, name, origin?: a|b, why}], joints_flipped: [{joint, name, origin: a|b, degrees}] (an origin's z turned more than 90° on its own part from where it is now), sketches_flipped: [{sketch, name, degrees}] (the sketch plane's normal turned more than 90°), sketches_failed: [{sketch, name, failing, folded}] (a solve that fails, or keeps a triangle's turn or an offset's side only by flipping it)} (or {value, ms, ok: false, error} where the parameter takes no such value); summary: {values, ok, slowest_ms, failed, joints_lost, joints_flipped, sketches_flipped, sketches_failed} (how many values show each)",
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
| [0.57.0](../../0.57.0/commands/inspect.parameter_sweep.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.parameter_sweep.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/inspect.parameter_sweep.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/inspect.parameter_sweep.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/inspect.parameter_sweep.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/inspect.parameter_sweep.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/inspect.parameter_sweep.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/inspect.parameter_sweep.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/inspect.parameter_sweep.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/inspect.parameter_sweep.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/inspect.parameter_sweep.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
