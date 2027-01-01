{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "motion.plot",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/motion.plot.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/motion.plot.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/motion.plot.json)

## Input JSON Schema

Play a motion study on a copy of the design and plot each joint value, with its velocity and acceleration (finite differences between samples), and optionally the path of a point of a part. The study plays as \`motion.play\` plays it, contact sets included. The design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` study ` | ` number \| string ` | Yes | The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first. |  |
| ` duration ` | ` number \| null ` | No | The seconds the whole study takes, 0.001 or more: velocities and accelerations are then per second, and the reply has \`time\`. Default (or \`null\`): per step. | default: ` null `; minimum: ` 0.001 `; maximum: ` 1000000000.0 ` |
| ` joints ` | ` array \| null ` | No | The joints to plot, each by id or name: every value of each. Default (or \`null\`): every joint that isn't suppressed. | maxItems: ` 256 ` |
| ` occurrence ` | ` number \| string ` \| ` array ` of (` integer `) | No | The part whose point to follow: an occurrence by id or name, or a path of occurrence ids. Given with \`point\`. |  |
| ` point ` | ` array ` of (` number `) \| ` object ` | No | The point to follow, \[x, y, z\] in world mm where the part is now. Given with \`occurrence\`. |  |
| ` samples ` | ` number ` | No | How many samples, from 3 to 1000 (rounded). Default: the study's steps + 1. | minimum: ` 3.0 `; maximum: ` 1000.0 ` |


### Structure: ` joints `

- ` Array item ` — ` number \| string `

### Structure: ` occurrence `

- ` anyOf 1 ` — ` number \| string `
- ` anyOf 2 ` — ` array ` of (` integer `): maxItems: ` 64 `
    - ` Array item ` — ` integer `: minimum: ` 0 `

### Structure: ` point `

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "dependentRequired": {
    "occurrence": [
      "point"
    ],
    "point": [
      "occurrence"
    ]
  },
  "description": "Play a motion study on a copy of the design and plot each joint value, with its velocity\nand acceleration (finite differences between samples), and optionally the path of a point of\na part. The study plays as `motion.play` plays it, contact sets included. The design is not\nchanged.",
  "properties": {
    "duration": {
      "default": null,
      "description": "The seconds the whole study takes, 0.001 or more: velocities and accelerations are then\nper second, and the reply has `time`. Default (or `null`): per step.",
      "maximum": 1000000000.0,
      "minimum": 0.001,
      "type": [
        "number",
        "null"
      ]
    },
    "joints": {
      "description": "The joints to plot, each by id or name: every value of each. Default (or `null`): every\njoint that isn't suppressed.",
      "items": {
        "type": [
          "number",
          "string"
        ]
      },
      "maxItems": 256,
      "type": [
        "array",
        "null"
      ]
    },
    "occurrence": {
      "anyOf": [
        {
          "type": [
            "number",
            "string"
          ]
        },
        {
          "items": {
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 64,
          "type": "array"
        }
      ],
      "description": "The part whose point to follow: an occurrence by id or name, or a path of occurrence ids.\nGiven with `point`."
    },
    "point": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "The point to follow, [x, y, z] in world mm where the part is now. Given with\n`occurrence`."
    },
    "samples": {
      "description": "How many samples, from 3 to 1000 (rounded). Default: the study's steps + 1.",
      "maximum": 1000.0,
      "minimum": 3.0,
      "type": "number"
    },
    "study": {
      "description": "The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "study"
  ],
  "title": "PlotParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`motion.plot\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joints ` | ` array ` of ([` PlotSeries `](#output-json-schema-type-plotseries)) | Yes |  |  |
| ` samples ` | ` integer ` | Yes | How many samples were taken: fewer than asked when the study stopped short. | minimum: ` 0 `; format: ` "uint" ` |
| ` step ` | ` array ` of (` number `) | Yes | The study step of each sample. |  |
| ` steps ` | ` integer ` | Yes | Its steps. | minimum: ` 0 `; format: ` "uint32" ` |
| ` stopped_at ` | ` integer \| null ` | Yes | The sample it stopped at, or \`null\` when it played to the end. | minimum: ` 0 `; format: ` "uint" ` |
| ` stopped_by_contact ` | ` object \| null ` | Yes | Where two parts in a contact set touched and stopped it, or \`null\`. |  |
| ` stopped_by_loop ` | ` object \| null ` | Yes | The joint whose closed loop could no longer close (\`\{joint\}\`), or \`null\`. |  |
| ` study ` | ` string ` | Yes | The study's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` point ` | [` PlottedPoint `](#output-json-schema-type-plottedpoint) \| ` null ` | No | With \`occurrence\` and \`point\` only. |  |
| ` time ` | ` array \| null ` | No | With a \`duration\` only: the time of each sample, in seconds. |  |
| ` unmoved ` | ` array ` of ([` UnmovedJoint `](#output-json-schema-type-unmovedjoint)) | No | The keyed joints classified as unable to move parts at the first sample, such as a chain joined to nothing grounded, as \`motion.play\` says. Their series still hold the values the study asks for. |  |


### Structure: ` joints `

- ` Array item ` — [` PlotSeries `](#output-json-schema-type-plotseries)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` point `

- ` anyOf 1 ` — [` PlottedPoint `](#output-json-schema-type-plottedpoint)
- ` anyOf 2 ` — ` null `

### Structure: ` step `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` time `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` unmoved `

- ` Array item ` — [` UnmovedJoint `](#output-json-schema-type-unmovedjoint)

### Referenced types

#### Output JSON Schema type PlotSeries

` object `

One joint value plotted.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` acceleration ` | ` array ` of (` number `) | Yes |  |  |
| ` acceleration_unit ` | ` string ` | Yes |  |  |
| ` dof ` | ` string \| null ` | Yes | The value's name (\`angle\`, \`distance\`, …). |  |
| ` index ` | ` integer ` | Yes | Which of its values. | minimum: ` 0 `; format: ` "uint" ` |
| ` joint ` | ` integer ` | Yes | The joint's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string \| null ` | Yes |  |  |
| ` unit ` | ` string ` | Yes | \`deg\` for an angle (unwrapped, so it runs on past a turn), \`mm\` for a distance. |  |
| ` value ` | ` array ` of (` number `) | Yes | At each sample. |  |
| ` velocity ` | ` array ` of (` number `) | Yes |  |  |
| ` velocity_unit ` | ` string ` | Yes | \`unit\` per second with a \`duration\`, else per step. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PlottedPoint

` object `

The path of the point a plot follows.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` acceleration ` | ` array ` of (` array ` of (` number `)) | Yes |  |  |
| ` acceleration_norm ` | ` array ` of (` number `) | Yes | The length of \`acceleration\` at each sample. |  |
| ` acceleration_unit ` | ` string ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The part's name (\`root\` for the design's own bodies). |  |
| ` position ` | ` array ` of (` array ` of (` number `)) | Yes | Where it is at each sample, \[x, y, z\] in world mm. |  |
| ` speed ` | ` array ` of (` number `) | Yes | The length of \`velocity\` at each sample. |  |
| ` unit ` | ` string ` | Yes | \`mm\`. |  |
| ` velocity ` | ` array ` of (` array ` of (` number `)) | Yes |  |  |
| ` velocity_unit ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type UnmovedJoint

` object `

A keyed joint that can move nothing, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string \| null ` | Yes | Its name, or \`null\` when the joint is gone. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "PlotSeries": {
      "description": "One joint value plotted.",
      "properties": {
        "acceleration": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        },
        "acceleration_unit": {
          "type": "string"
        },
        "dof": {
          "description": "The value's name (`angle`, `distance`, …).",
          "type": [
            "string",
            "null"
          ]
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
        "name": {
          "type": [
            "string",
            "null"
          ]
        },
        "unit": {
          "description": "`deg` for an angle (unwrapped, so it runs on past a turn), `mm` for a distance.",
          "type": "string"
        },
        "value": {
          "description": "At each sample.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        },
        "velocity": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        },
        "velocity_unit": {
          "description": "`unit` per second with a `duration`, else per step.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "index",
        "dof",
        "unit",
        "velocity_unit",
        "acceleration_unit",
        "value",
        "velocity",
        "acceleration"
      ],
      "type": "object"
    },
    "PlottedPoint": {
      "description": "The path of the point a plot follows.",
      "properties": {
        "acceleration": {
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "type": "array"
        },
        "acceleration_norm": {
          "description": "The length of `acceleration` at each sample.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        },
        "acceleration_unit": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence": {
          "description": "The part's name (`root` for the design's own bodies).",
          "type": "string"
        },
        "position": {
          "description": "Where it is at each sample, [x, y, z] in world mm.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "type": "array"
        },
        "speed": {
          "description": "The length of `velocity` at each sample.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        },
        "unit": {
          "description": "`mm`.",
          "type": "string"
        },
        "velocity": {
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "type": "array"
        },
        "velocity_unit": {
          "type": "string"
        }
      },
      "required": [
        "occurrence",
        "unit",
        "velocity_unit",
        "acceleration_unit",
        "position",
        "velocity",
        "acceleration",
        "speed",
        "acceleration_norm"
      ],
      "type": "object"
    },
    "UnmovedJoint": {
      "description": "A keyed joint that can move nothing, and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name, or `null` when the joint is gone.",
          "type": [
            "string",
            "null"
          ]
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `motion.plot` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joints": {
      "items": {
        "$ref": "#/$defs/PlotSeries"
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
    "point": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlottedPoint"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `occurrence` and `point` only."
    },
    "samples": {
      "description": "How many samples were taken: fewer than asked when the study stopped short.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "step": {
      "description": "The study step of each sample.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": "array"
    },
    "steps": {
      "description": "Its steps.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "stopped_at": {
      "description": "The sample it stopped at, or `null` when it played to the end.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "stopped_by_contact": {
      "additionalProperties": true,
      "description": "Where two parts in a contact set touched and stopped it, or `null`.",
      "type": [
        "object",
        "null"
      ]
    },
    "stopped_by_loop": {
      "additionalProperties": true,
      "description": "The joint whose closed loop could no longer close (`{joint}`), or `null`.",
      "type": [
        "object",
        "null"
      ]
    },
    "study": {
      "description": "The study's name.",
      "type": "string"
    },
    "time": {
      "description": "With a `duration` only: the time of each sample, in seconds.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "unmoved": {
      "description": "The keyed joints classified as unable to move parts at the first sample, such as a chain\njoined to nothing grounded, as `motion.play` says. Their series still hold the values the\nstudy asks for.",
      "items": {
        "$ref": "#/$defs/UnmovedJoint"
      },
      "type": "array"
    }
  },
  "required": [
    "study",
    "steps",
    "samples",
    "step",
    "joints",
    "stopped_at",
    "stopped_by_loop",
    "stopped_by_contact"
  ],
  "title": "MotionPlot",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
study: id|name; joints?: [id|name] (default: every joint that moves); occurrence? and point? (a point of a part to follow, as motion.trace takes them); samples? (3…1000, default the study's steps + 1); duration?: seconds the whole study takes, 0.001 or more (velocities and accelerations then per second, else per step) → step: [the study step of each sample], time?: [s], joints: [{joint, name, index, dof, unit, value, velocity, acceleration, velocity_unit, acceleration_unit}] (degrees for angles, mm for distances; angles unwrapped), point?: {occurrence, position: [[x,y,z]…], velocity, acceleration (vectors), speed, acceleration_norm, unit, velocity_unit, acceleration_unit}, samples (taken), stopped_at, stopped_by_loop, stopped_by_contact, unmoved?: [{joint, name, reason}] (keyed joints that can move nothing, as motion.play names them). The study plays as motion.play plays it, each sample driven from the one before, on a copy (the design is not changed); velocities and accelerations are finite differences between samples (central, one-sided at the ends)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "graph",
  "id": "motion.plot",
  "label": "Plot Motion Study",
  "panel": "",
  "params": "study: id|name; joints?: [id|name] (default: every joint that moves); occurrence? and point? (a point of a part to follow, as motion.trace takes them); samples? (3…1000, default the study's steps + 1); duration?: seconds the whole study takes, 0.001 or more (velocities and accelerations then per second, else per step) → step: [the study step of each sample], time?: [s], joints: [{joint, name, index, dof, unit, value, velocity, acceleration, velocity_unit, acceleration_unit}] (degrees for angles, mm for distances; angles unwrapped), point?: {occurrence, position: [[x,y,z]…], velocity, acceleration (vectors), speed, acceleration_norm, unit, velocity_unit, acceleration_unit}, samples (taken), stopped_at, stopped_by_loop, stopped_by_contact, unmoved?: [{joint, name, reason}] (keyed joints that can move nothing, as motion.play names them). The study plays as motion.play plays it, each sample driven from the one before, on a copy (the design is not changed); velocities and accelerations are finite differences between samples (central, one-sided at the ends)",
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
| 0.73.0 | metadata changed | output: modified |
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
