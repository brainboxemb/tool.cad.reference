{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "motion.study",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/motion.study.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/motion.study.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/motion.study.json)

## Input JSON Schema

Make a motion study, which drives joints along a timeline of steps: each key gives one value of one joint at some steps, linear in between and held before the first and after the last, with optional step-keyed configuration switches (\`configs\`) and parameter overrides (\`params\`). With \`study\`, change that study instead. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` configs ` | ` array ` of (` object `) | No | Step-keyed configuration row switches \`\[\{step, config\}\]\`, replacing any the study has. | maxItems: ` 256 ` |
| ` keys ` | ` array ` of (` object `) | No | The study's keys, replacing any it has (at most 1000). Each drives one value of one joint: \`joint\` by id or name, \`index\` the value (0 for a revolute's angle; default 0), \`points\` as \[step, value\] pairs (1 to 10 000), a value being degrees for an angle and mm for a distance, or an expression (parameter expressions are stored and re-evaluated on parameter and configuration changes), and optional parallel \`expressions\` (\`null\` for plain numbers) so \`motion.list\` keys round-trip unchanged. | maxItems: ` 1000 ` |
| ` name ` | ` string \| null ` | No | The study's name; blank text keeps it. Default for a new one: "Motion Study" and the first number no study's name has. | default: ` null ` |
| ` params ` | ` array ` of (` object `) | No | Step-keyed parameter overrides \`\[\{step, name, value\}\]\`, replacing any the study has. | maxItems: ` 1024 ` |
| ` remove_joint_track ` | [` MotionStudyJointTrack `](#input-json-schema-type-motionstudyjointtrack) | No | Remove exactly one saved (joint, degree of freedom) track; cannot be combined with \`keys\`. |  |
| ` steps ` | ` number ` | No | How many steps the timeline has: 1 to 100 000 (a fraction rounds). Default for a new one: 100. | minimum: ` 1 `; maximum: ` 100000 `; format: ` "double" ` |
| ` study ` | ` number \| string ` | No | A study to change, by id (a number) or name; left out, a new one is made. |  |


### Structure: ` configs `

- ` Array item ` — ` object `
    - ` config ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 128 `
    - ` step ` — ` integer ` (required in this object): minimum: ` 0 `; maximum: ` 100000 `

### Structure: ` keys `

- ` Array item ` — ` object `
    - ` curves ` — ` array ` of (` null ` \| ` string `): Per-segment formula expressions evaluated with local \`step\` and normalized \`t\` (\`0..=1\`) plus design parameters, or null to use the segment's easing. Requires \`points\` in strictly increasing step order when non-empty. maxItems: ` 10000 `
        - ` Array item ` — ` null ` \| ` string `
            - ` anyOf 1 ` — ` null `
            - ` anyOf 2 ` — ` string `
    - ` easings ` — ` array ` of (` enum `): Per-segment easing curves parallel to consecutive point intervals: \`linear\` (default), \`ease\_in\`, \`ease\_out\`, \`ease\_in\_out\`, or \`step\`. Requires \`points\` in strictly increasing step order when non-empty. maxItems: ` 10000 `
        - ` Array item ` — ` enum `: enum: ` ["linear", "ease_in", "ease_out", "ease_in_out", "step"] `
    - ` expressions ` — ` array ` of (` string \| null `): Optional expressions parallel to \`points\` (\`null\` for a plain number), matching \`motion.list\` so listed keys round-trip unchanged. minItems: ` 1 `; maxItems: ` 10000 `
        - ` Array item ` — ` string \| null `
    - ` index ` — ` integer `: minimum: ` 0 `
    - ` joint ` — ` number \| string ` (required in this object)
    - ` points ` — ` array ` of (` array<not specified> `) (required in this object): minItems: ` 1 `; maxItems: ` 10000 `
        - ` Array item ` — ` array<not specified> `: minItems: ` 2 `
            - ` Item 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
            - ` Item 2 ` — ` number ` \| ` string `
                - Further nesting: see exact JSON Schema.

### Structure: ` params `

- ` Array item ` — ` object `
    - ` name ` — ` string ` (required in this object): minLength: ` 1 `; maxLength: ` 128 `
    - ` step ` — ` integer ` (required in this object): minimum: ` 0 `; maximum: ` 100000 `
    - ` value ` — ` string ` \| ` number ` (required in this object)
        - ` anyOf 1 ` — ` string `
        - ` anyOf 2 ` — ` number `

### Referenced types

#### Input JSON Schema type MotionStudyJointTrack

` object `

Stable identity of a joint track, not its order or display label.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` index ` | ` integer ` | Yes | Zero-based degree of freedom on that joint. | minimum: ` 0 `; format: ` "uint" ` |
| ` joint ` | ` integer ` | Yes | Saved joint ID from motion.list. | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "MotionStudyJointTrack": {
      "additionalProperties": false,
      "description": "Stable identity of a joint track, not its order or display label.",
      "properties": {
        "index": {
          "description": "Zero-based degree of freedom on that joint.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "joint": {
          "description": "Saved joint ID from motion.list.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "joint",
        "index"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make a motion study, which drives joints along a timeline of steps: each key gives one value of\none joint at some steps, linear in between and held before the first and after the last, with\noptional step-keyed configuration switches (`configs`) and parameter overrides (`params`). With\n`study`, change that study instead. One undo step.",
  "properties": {
    "configs": {
      "description": "Step-keyed configuration row switches `[{step, config}]`, replacing any the study has.",
      "items": {
        "properties": {
          "config": {
            "maxLength": 128,
            "minLength": 1,
            "type": "string"
          },
          "step": {
            "maximum": 100000,
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "step",
          "config"
        ],
        "type": "object"
      },
      "maxItems": 256,
      "type": "array"
    },
    "keys": {
      "description": "The study's keys, replacing any it has (at most 1000). Each drives one value of one joint: `joint` by id or name, `index` the value (0 for a revolute's angle; default 0), `points` as [step, value] pairs (1 to 10 000), a value being degrees for an angle and mm for a distance, or an expression (parameter expressions are stored and re-evaluated on parameter and configuration changes), and optional parallel `expressions` (`null` for plain numbers) so `motion.list` keys round-trip unchanged.",
      "items": {
        "properties": {
          "curves": {
            "description": "Per-segment formula expressions evaluated with local `step` and normalized `t` (`0..=1`) plus design parameters, or null to use the segment's easing. Requires `points` in strictly increasing step order when non-empty.",
            "items": {
              "anyOf": [
                {
                  "type": "null"
                },
                {
                  "type": "string"
                }
              ]
            },
            "maxItems": 10000,
            "type": "array"
          },
          "easings": {
            "description": "Per-segment easing curves parallel to consecutive point intervals: `linear` (default), `ease_in`, `ease_out`, `ease_in_out`, or `step`. Requires `points` in strictly increasing step order when non-empty.",
            "items": {
              "enum": [
                "linear",
                "ease_in",
                "ease_out",
                "ease_in_out",
                "step"
              ]
            },
            "maxItems": 10000,
            "type": "array"
          },
          "expressions": {
            "description": "Optional expressions parallel to `points` (`null` for a plain number), matching `motion.list` so listed keys round-trip unchanged.",
            "items": {
              "type": [
                "string",
                "null"
              ]
            },
            "maxItems": 10000,
            "minItems": 1,
            "type": "array"
          },
          "index": {
            "minimum": 0,
            "type": "integer"
          },
          "joint": {
            "type": [
              "number",
              "string"
            ]
          },
          "points": {
            "items": {
              "minItems": 2,
              "prefixItems": [
                {
                  "exclusiveMaximum": 1000000000.0,
                  "exclusiveMinimum": -1000000000.0,
                  "type": "number"
                },
                {
                  "anyOf": [
                    {
                      "exclusiveMaximum": 1000000000.0,
                      "exclusiveMinimum": -1000000000.0,
                      "type": "number"
                    },
                    {
                      "type": "string"
                    }
                  ]
                }
              ],
              "type": "array"
            },
            "maxItems": 10000,
            "minItems": 1,
            "type": "array"
          }
        },
        "required": [
          "joint",
          "points"
        ],
        "type": "object"
      },
      "maxItems": 1000,
      "type": "array"
    },
    "name": {
      "default": null,
      "description": "The study's name; blank text keeps it. Default for a new one: \"Motion Study\" and the first\nnumber no study's name has.",
      "type": [
        "string",
        "null"
      ]
    },
    "params": {
      "description": "Step-keyed parameter overrides `[{step, name, value}]`, replacing any the study has.",
      "items": {
        "properties": {
          "name": {
            "maxLength": 128,
            "minLength": 1,
            "type": "string"
          },
          "step": {
            "maximum": 100000,
            "minimum": 0,
            "type": "integer"
          },
          "value": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "type": "number"
              }
            ]
          }
        },
        "required": [
          "step",
          "name",
          "value"
        ],
        "type": "object"
      },
      "maxItems": 1024,
      "type": "array"
    },
    "remove_joint_track": {
      "$ref": "#/$defs/MotionStudyJointTrack",
      "description": "Remove exactly one saved (joint, degree of freedom) track; cannot be combined with `keys`."
    },
    "steps": {
      "description": "How many steps the timeline has: 1 to 100 000 (a fraction rounds). Default for a new one: 100.",
      "format": "double",
      "maximum": 100000,
      "minimum": 1,
      "type": "number"
    },
    "study": {
      "description": "A study to change, by id (a number) or name; left out, a new one is made.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "title": "MotionStudyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`motion.study\` returns: the study made or changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` keys ` | ` integer ` | Yes | How many keys it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` steps ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` study ` | ` integer ` | Yes | The study's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of (` string `) | No | One for each key that asks a joint value for more than its limits allow (how many of its points do, and the furthest): playing the study holds the value at the limit. Left out when there is none. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `motion.study` returns: the study made or changed.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "keys": {
      "description": "How many keys it has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "steps": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "study": {
      "description": "The study's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "warnings": {
      "description": "One for each key that asks a joint value for more than its limits allow (how many of its\npoints do, and the furthest): playing the study holds the value at the limit. Left out\nwhen there is none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "study",
    "name",
    "steps",
    "keys"
  ],
  "title": "MotionStudySaved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name?; study? (edit an existing one); steps? (timeline length, default 100); keys?: [{joint, index?, points: [[step, value], …], easings?, curves?, expressions?}] (values: degrees for angles, mm for distances, or expressions; optional `expressions` matches `points` in length with `null` for plain numbers so `motion.list` keys round-trip unchanged; expressions naming parameters are kept and re-evaluated when parameters or configurations change); remove_joint_track?: {joint: numeric id, index: degree of freedom} (remove a saved degree of freedom track from an existing study, mutually exclusive with keys); configs?: [{step, config}] (step-keyed configuration switches); params?: [{step, name, value}] (step-keyed parameter overrides) → study, name, steps, keys, warnings?: [string] (one for each key that asks a joint value for more than its limits allow: motion.play holds the value at the limit)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "play",
  "id": "motion.study",
  "label": "Motion Study",
  "panel": "ASSEMBLE",
  "params": "name?; study? (edit an existing one); steps? (timeline length, default 100); keys?: [{joint, index?, points: [[step, value], …], easings?, curves?, expressions?}] (values: degrees for angles, mm for distances, or expressions; optional `expressions` matches `points` in length with `null` for plain numbers so `motion.list` keys round-trip unchanged; expressions naming parameters are kept and re-evaluated when parameters or configurations change); remove_joint_track?: {joint: numeric id, index: degree of freedom} (remove a saved degree of freedom track from an existing study, mutually exclusive with keys); configs?: [{step, config}] (step-keyed configuration switches); params?: [{step, name, value}] (step-keyed parameter overrides) → study, name, steps, keys, warnings?: [string] (one for each key that asks a joint value for more than its limits allow: motion.play holds the value at the limit)",
  "ribbon": [
    {
      "group": "Motion",
      "in_menu": false,
      "label": "Motion Study",
      "tab": "Assemble"
    }
  ],
  "shortcut": null,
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | input: modified, output: modified |
| 0.53.0 | metadata changed | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
