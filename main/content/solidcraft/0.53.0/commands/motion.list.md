{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.53.0",
  "title": "motion.list",
  "type": "reference",
  "url": "/solidcraft/0.53.0/commands/motion.list.html"
}

[Registry JSON](../../../../solidcraft/0.53.0/commands/motion.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.53.0/describe/motion.list.json)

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
| ` errors ` | ` array ` of (` string `) | No | Expressions in this study that could not currently be evaluated. Left out when every expression evaluates cleanly. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
| ` expressions ` | ` array ` of (` string \| null `) | No | Expressions each point's value follows, parallel to \`points\` (\`null\` for a plain number). Left out when no point of this key follows an expression. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "MotionStudyInfo": {
      "description": "A motion study, in the form `motion.study` takes its keys back unchanged.",
      "properties": {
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

```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "motion.list",
  "label": "List Motion Studies",
  "panel": "",
  "params": "",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/motion.list.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/motion.list.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/motion.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/motion.list.md) | unchanged | output: modified |
| 0.53.0 (current) | unchanged | output: modified |
| [0.52.0](../../0.52.0/commands/motion.list.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/motion.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/motion.list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/motion.list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/motion.list.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/motion.list.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/motion.list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
