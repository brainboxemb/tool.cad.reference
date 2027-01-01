{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "motion.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/motion.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/motion.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/motion.list.json)

## Input JSON Schema

List the design's motion studies, each with its keys in the units \`motion.study\` takes, and its associative traces. Nothing is changed.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the design's motion studies, each with its keys in the units `motion.study` takes, and its\nassociative traces. Nothing is changed.",
  "title": "MotionListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`motion.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` studies ` | ` array ` of ([` MotionStudyInfo `](#output-json-schema-type-motionstudyinfo)) | Yes |  |  |
| ` traces ` | ` array ` of (` object `) | Yes | The design's associative traces, each \`\{sketch, motion, samples, error\}\`: the sketch (by id) the trace draws into, the motion it follows (a joint's range or a study), how many samples it takes (\`null\`: automatic), and why it last failed (\`null\` when it didn't). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` studies `

- ` Array item ` — [` MotionStudyInfo `](#output-json-schema-type-motionstudyinfo)

### Structure: ` traces `

- ` Array item ` — ` object `

### Referenced types

#### Output JSON Schema type MotionStudyInfo

` object `

A motion study, in the form \`motion.study\` takes its keys back unchanged.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` keys ` | ` array ` of ([` MotionStudyKeyInfo `](#output-json-schema-type-motionstudykeyinfo)) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` steps ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` configs ` | ` array ` of ([` StudyConfigKeyInfo `](#output-json-schema-type-studyconfigkeyinfo)) | No | Step-keyed configuration row switches. Left out when empty. |  |
| ` errors ` | ` array ` of (` string `) | No | Expressions in this study that could not currently be evaluated. Left out when every expression evaluates cleanly. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` params ` | ` array ` of ([` StudyParamKeyInfo `](#output-json-schema-type-studyparamkeyinfo)) | No | Step-keyed parameter overrides. Left out when empty. |  |


#### Output JSON Schema type MotionStudyKeyInfo

` object `

One key of a study.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` index ` | ` integer ` | Yes | Which of its values. | minimum: ` 0 `; format: ` "uint" ` |
| ` joint ` | ` integer ` | Yes | The joint's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` joint_name ` | ` string ` | Yes | Its name; its id, as text, when the joint is gone. |  |
| ` points ` | ` array ` of (` array ` of (` number `)) | Yes | \[step, value\] pairs, evaluated against the current parameters. |  |
| ` unit ` | ` string ` | Yes | \`deg\` for an angle, \`mm\` for a distance: the unit of the points' values. |  |
| ` curves ` | ` array ` of (` string \| null `) | No | Per-segment \`step\`/\`t\` formula expressions (\`null\` where easing is used). Left out when no segment uses a curve formula. |  |
| ` easings ` | ` array ` of (` enum `) | No | Per-segment easing (\`linear\`, \`ease\_in\`, \`ease\_out\`, \`ease\_in\_out\`, \`step\`). Left out when every segment is \`linear\`. |  |
| ` expressions ` | ` array ` of (` string \| null `) | No | Expressions each point's value follows, parallel to \`points\` (\`null\` for a plain number). Left out when no point of this key follows an expression. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StudyConfigKeyInfo

` object `

One step-keyed configuration switch of a motion study.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` config ` | ` string ` | Yes |  |  |
| ` step ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StudyParamKeyInfo

` object `

One step-keyed parameter override of a motion study.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` step ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` value ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "MotionStudyInfo": {
      "description": "A motion study, in the form `motion.study` takes its keys back unchanged.",
      "properties": {
        "configs": {
          "description": "Step-keyed configuration row switches. Left out when empty.",
          "items": {
            "$ref": "#/$defs/StudyConfigKeyInfo"
          },
          "type": "array"
        },
        "errors": {
          "description": "Expressions in this study that could not currently be evaluated. Left out when every\nexpression evaluates cleanly.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "keys": {
          "items": {
            "$ref": "#/$defs/MotionStudyKeyInfo"
          },
          "type": "array"
        },
        "name": {
          "type": "string"
        },
        "params": {
          "description": "Step-keyed parameter overrides. Left out when empty.",
          "items": {
            "$ref": "#/$defs/StudyParamKeyInfo"
          },
          "type": "array"
        },
        "steps": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "id",
        "name",
        "steps",
        "keys"
      ],
      "type": "object"
    },
    "MotionStudyKeyInfo": {
      "description": "One key of a study.",
      "properties": {
        "curves": {
          "description": "Per-segment `step`/`t` formula expressions (`null` where easing is used). Left out when no\nsegment uses a curve formula.",
          "items": {
            "type": [
              "string",
              "null"
            ]
          },
          "type": "array"
        },
        "easings": {
          "description": "Per-segment easing (`linear`, `ease_in`, `ease_out`, `ease_in_out`, `step`). Left out when\nevery segment is `linear`.",
          "items": {
            "enum": [
              "linear",
              "ease_in",
              "ease_out",
              "ease_in_out",
              "step"
            ]
          },
          "type": "array"
        },
        "expressions": {
          "description": "Expressions each point's value follows, parallel to `points` (`null` for a plain number).\nLeft out when no point of this key follows an expression.",
          "items": {
            "type": [
              "string",
              "null"
            ]
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "Which of its values.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "joint": {
          "description": "The joint's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "joint_name": {
          "description": "Its name; its id, as text, when the joint is gone.",
          "type": "string"
        },
        "points": {
          "description": "[step, value] pairs, evaluated against the current parameters.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "type": "array"
        },
        "unit": {
          "description": "`deg` for an angle, `mm` for a distance: the unit of the points' values.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "joint_name",
        "index",
        "unit",
        "points"
      ],
      "type": "object"
    },
    "StudyConfigKeyInfo": {
      "description": "One step-keyed configuration switch of a motion study.",
      "properties": {
        "config": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "step": {
          "format": "uint32",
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
    "StudyParamKeyInfo": {
      "description": "One step-keyed parameter override of a motion study.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "step": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "value": {
          "type": "string"
        }
      },
      "required": [
        "step",
        "name",
        "value"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `motion.list` returns.",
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
    "studies": {
      "items": {
        "$ref": "#/$defs/MotionStudyInfo"
      },
      "type": "array"
    },
    "traces": {
      "description": "The design's associative traces, each `{sketch, motion, samples, error}`: the sketch\n(by id) the trace draws into, the motion it follows (a joint's range or a study), how many\nsamples it takes (`null`: automatic), and why it last failed (`null` when it didn't).",
      "items": {
        "additionalProperties": true,
        "type": "object"
      },
      "type": "array"
    }
  },
  "required": [
    "studies",
    "traces"
  ],
  "title": "MotionStudies",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → studies: [{id, name, steps, keys: [{joint, joint_name, index, unit, points: [[step, value]], expressions?, easings?, curves?}], configs?, params?, errors?}], key values in the units motion.study takes (deg or mm), so a listed study's keys can go back to motion.study unchanged (to change that study, pass its id as study: motion.study takes no id key); traces: [{sketch, motion, samples, error}], the design's associative traces. Read-only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "motion.list",
  "label": "List Motion Studies",
  "panel": "",
  "params": "no parameters → studies: [{id, name, steps, keys: [{joint, joint_name, index, unit, points: [[step, value]], expressions?, easings?, curves?}], configs?, params?, errors?}], key values in the units motion.study takes (deg or mm), so a listed study's keys can go back to motion.study unchanged (to change that study, pass its id as study: motion.study takes no id key); traces: [{sketch, motion, samples, error}], the design's associative traces. Read-only",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | output: modified |
| 0.53.0 | unchanged | output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
