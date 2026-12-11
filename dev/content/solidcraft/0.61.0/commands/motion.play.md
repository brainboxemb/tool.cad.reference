{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "motion.play",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/motion.play.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/motion.play.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/motion.play.json)

## Input JSON Schema

Play a motion study: set its joints to the study's values at one step (contact sets stop them where parts would pass through each other), and report where the parts went. One undo step, or with \`preview\` none: the step is only shown.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` step ` | ` number ` | Yes | The step to play to: 0 to the study's \`steps\` (a number outside is taken to the nearer end; a fraction falls between two steps). |  |
| ` study ` | ` number \| string ` | Yes | The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first. |  |
| ` preview ` | ` boolean \| null ` | No | True: only show the step, as a joint drag shows its frames: the design, its history and its file stay as they are, so the step adds no undo step and is not autosaved, and \`positions\` is empty. For playing a study live, step after step. A play without \`preview\` applies its step and ends the preview. Studies that key configurations or parameters can't be previewed. Default: false. | default: ` null ` |
| ` quiet ` | ` boolean \| null ` | No | True: \`positions\` lists only the occurrences that moved. Default: false, every occurrence. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Play a motion study: set its joints to the study's values at one step (contact sets stop them\nwhere parts would pass through each other), and report where the parts went. One undo step,\nor with `preview` none: the step is only shown.",
  "properties": {
    "preview": {
      "default": null,
      "description": "True: only show the step, as a joint drag shows its frames: the design, its history and\nits file stay as they are, so the step adds no undo step and is not autosaved, and\n`positions` is empty. For playing a study live, step after step. A play without `preview`\napplies its step and ends the preview. Studies that key configurations or parameters\ncan't be previewed. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "quiet": {
      "default": null,
      "description": "True: `positions` lists only the occurrences that moved. Default: false, every occurrence.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "step": {
      "description": "The step to play to: 0 to the study's `steps` (a number outside is taken to the nearer end; a fraction falls between two steps).",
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
    "study",
    "step"
  ],
  "title": "PlayParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`motion.play\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conflicts ` | ` integer ` | Yes | How many of the joints' conditions the solver couldn't meet. | minimum: ` 0 `; format: ` "uint" ` |
| ` moved ` | ` boolean ` | Yes | Whether any occurrence moved. |  |
| ` positions ` | ` array ` of ([` PartPose `](#output-json-schema-type-partpose)) | Yes | Where the occurrences are now: every one, or with \`quiet\` only those that moved; with \`preview\` none. |  |
| ` stopped_by_contact ` | [` ContactStop `](#output-json-schema-type-contactstop) \| ` null ` | Yes | Where contact stopped them, or \`null\`. |  |
| ` stopped_by_loop ` | [` LoopStop `](#output-json-schema-type-loopstop) \| ` null ` | Yes | Where a loop stopped them, or \`null\`. |  |
| ` unmoved ` | ` array ` of ([` UnmovedJoint `](#output-json-schema-type-unmovedjoint)) | Yes | The keyed joints that can move nothing, such as a chain joined to nothing grounded. |  |
| ` values ` | ` array ` of ([` DrivenJoint `](#output-json-schema-type-drivenjoint)) | Yes | Each joint driven, with its values. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` positions `

- ` Array item ` — [` PartPose `](#output-json-schema-type-partpose)

### Structure: ` stopped_by_contact `

- ` anyOf 1 ` — [` ContactStop `](#output-json-schema-type-contactstop)
- ` anyOf 2 ` — ` null `

### Structure: ` stopped_by_loop `

- ` anyOf 1 ` — [` LoopStop `](#output-json-schema-type-loopstop)
- ` anyOf 2 ` — ` null `

### Structure: ` unmoved `

- ` Array item ` — [` UnmovedJoint `](#output-json-schema-type-unmovedjoint)

### Structure: ` values `

- ` Array item ` — [` DrivenJoint `](#output-json-schema-type-drivenjoint)

### Referenced types

#### Output JSON Schema type ContactStop

` object `

Where contact stopped the joints: two parts touched.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The two parts, by name. |  |
| ` b ` | ` string ` | Yes |  |  |
| ` fraction ` | ` number ` | Yes | How far the joints got towards the values asked for, from 0 to 1. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type DrivenJoint

` object `

A joint's values after it was driven.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` values ` | ` array \| null ` | Yes | Its values, or \`null\` when the joint is gone. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LoopStop

` object `

Where a closed loop of joints could no longer close.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fraction ` | ` number ` | Yes | How far the joints got towards the values asked for, from 0 to 1. | format: ` "double" ` |
| ` joint ` | ` string ` | Yes | The joint whose loop opens first, by name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NamedJointValue

` object `

One value of a joint, as \`joint.list\` gives it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` limits ` | ` array \| null ` | Yes | The value's limits, \[lowest, highest\], or \`null\` when it has none. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` name ` | ` string ` | Yes | Which value (\`angle\`, \`distance\`, …). |  |
| ` unit ` | ` string ` | Yes | \`deg\` or \`mm\`. |  |
| ` value ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PartPose

` object `

Where an occurrence is placed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | ` string ` | Yes | The occurrence, by name. |  |
| ` pose ` | [` Pose `](#output-json-schema-type-pose) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Pose

` object `

A placement: its origin and axes, in world coordinates (mm).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` origin ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` x ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` y ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` z ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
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
    "ContactStop": {
      "description": "Where contact stopped the joints: two parts touched.",
      "properties": {
        "a": {
          "description": "The two parts, by name.",
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "How far the joints got towards the values asked for, from 0 to 1.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "a",
        "b",
        "fraction"
      ],
      "type": "object"
    },
    "DrivenJoint": {
      "description": "A joint's values after it was driven.",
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
        "values": {
          "description": "Its values, or `null` when the joint is gone.",
          "items": {
            "$ref": "#/$defs/NamedJointValue"
          },
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "joint",
        "values"
      ],
      "type": "object"
    },
    "LoopStop": {
      "description": "Where a closed loop of joints could no longer close.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "How far the joints got towards the values asked for, from 0 to 1.",
          "format": "double",
          "type": "number"
        },
        "joint": {
          "description": "The joint whose loop opens first, by name.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "fraction"
      ],
      "type": "object"
    },
    "NamedJointValue": {
      "description": "One value of a joint, as `joint.list` gives it.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "limits": {
          "description": "The value's limits, [lowest, highest], or `null` when it has none.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "name": {
          "description": "Which value (`angle`, `distance`, …).",
          "type": "string"
        },
        "unit": {
          "description": "`deg` or `mm`.",
          "type": "string"
        },
        "value": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "name",
        "value",
        "unit",
        "limits"
      ],
      "type": "object"
    },
    "PartPose": {
      "description": "Where an occurrence is placed.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrence, by name.",
          "type": "string"
        },
        "pose": {
          "$ref": "#/$defs/Pose"
        }
      },
      "required": [
        "occurrence",
        "pose"
      ],
      "type": "object"
    },
    "Pose": {
      "description": "A placement: its origin and axes, in world coordinates (mm).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "origin": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "x": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "y": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "z": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "origin",
        "x",
        "y",
        "z"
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
  "description": "What `motion.play` returns.",
  "properties": {
    "conflicts": {
      "description": "How many of the joints' conditions the solver couldn't meet.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "moved": {
      "description": "Whether any occurrence moved.",
      "type": "boolean"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "positions": {
      "description": "Where the occurrences are now: every one, or with `quiet` only those that moved; with\n`preview` none.",
      "items": {
        "$ref": "#/$defs/PartPose"
      },
      "type": "array"
    },
    "stopped_by_contact": {
      "anyOf": [
        {
          "$ref": "#/$defs/ContactStop"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where contact stopped them, or `null`."
    },
    "stopped_by_loop": {
      "anyOf": [
        {
          "$ref": "#/$defs/LoopStop"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where a loop stopped them, or `null`."
    },
    "unmoved": {
      "description": "The keyed joints that can move nothing, such as a chain joined to nothing grounded.",
      "items": {
        "$ref": "#/$defs/UnmovedJoint"
      },
      "type": "array"
    },
    "values": {
      "description": "Each joint driven, with its values.",
      "items": {
        "$ref": "#/$defs/DrivenJoint"
      },
      "type": "array"
    }
  },
  "required": [
    "values",
    "stopped_by_contact",
    "stopped_by_loop",
    "conflicts",
    "moved",
    "positions",
    "unmoved"
  ],
  "title": "StudyPlayed",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
study: id|name; step (0…steps) — sets the joints to the study's values there (contact sets stop them); quiet?: bool (positions of only the occurrences that moved); preview?: bool (only show the step, as a joint drag shows its frames: no undo step, no autosave, no positions; for playing a study live; a play without it applies its step and ends the preview) → values: [{joint, values: [{name, value, unit}]}], positions, moved: whether any occurrence moved, unmoved: [{joint, name, reason}] (keyed joints that can move nothing, such as a chain joined to nothing grounded)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "play",
  "id": "motion.play",
  "label": "Play Motion Study",
  "panel": "",
  "params": "study: id|name; step (0…steps) — sets the joints to the study's values there (contact sets stop them); quiet?: bool (positions of only the occurrences that moved); preview?: bool (only show the step, as a joint drag shows its frames: no undo step, no autosave, no positions; for playing a study live; a play without it applies its step and ends the preview) → values: [{joint, values: [{name, value, unit}]}], positions, moved: whether any occurrence moved, unmoved: [{joint, name, reason}] (keyed joints that can move nothing, such as a chain joined to nothing grounded)",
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
| 0.61.0 (current) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/motion.play.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/motion.play.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/motion.play.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/motion.play.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/motion.play.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/motion.play.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/motion.play.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/motion.play.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/motion.play.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/motion.play.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/motion.play.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
